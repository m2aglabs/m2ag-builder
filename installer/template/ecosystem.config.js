module.exports = {
    apps : [
        {
            name: 'service',
            cwd: '/--HOME--/m2ag-labs',
            script: './builder.py',
            interpreter: '/--HOME--/venv/bin/python3'
        },
        {
            name: 'core',
            cwd: '/--HOME--',
            script: './service.py',
            interpreter: '/--HOME--/venv/bin/python3',
        }
    ]
  };