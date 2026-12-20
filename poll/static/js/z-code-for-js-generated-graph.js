// Fetching JSON output from Python file (views.py) and beginning operations

fetch('../static/json/...').then(function(response) {
  return response.json();
}).then(function(json) {

  date = [];
  // Convert previous Python date objects into JavaScript date objects
  for (let i of Object.values(json.Date_zip)) {
    d = new Date(String(i[0])+'/'+String(i[1])+'/'+String(i[2])); //NOTE: THIS IS IN USA DATE FORMAT
    // Place objects into date array
    date.push(d)
  };

  // Unpack other relevant data from JSON and define graph for the data

  var optionOne = {
    x: date,
    y: json.Yes,
    mode: 'lines',
    name: 'Yes'
  };

  var optionTwo = {
    x: date,
    y: json.No,
    mode: 'lines',
    name: 'No'
  };

  var optionThree = {
    x: date,
    y: json.Unsure,
    mode: 'lines',
    name: 'Not sure'
  };

  var jsData = [optionOne, optionTwo, optionThree];
  var layout = {
    xaxis: {
      title: 'Date'
    },
    yaxis: {
      title: 'Percentage',
      tickformat: 'p',
      range: [0,1]
    }
  };

  Plotly.newPlot('myDiv', jsData, layout);

  }).catch(function(err) {
  console.log('Problem(s) processing this request: ' + err);
})
