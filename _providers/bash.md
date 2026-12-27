---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 26
common:
- group: auth
  href: https://artifacts.apis.io/bash/security/bash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bash-domain-security.yml
- group: company
  title: GNU Bash
  type: Website
  url: https://www.gnu.org/software/bash/
- group: docs
  title: Bash Reference Manual
  type: Documentation
  url: https://www.gnu.org/software/bash/manual/bash.html
- group: company
  title: Source Code Repository
  type: Website
  url: https://git.savannah.gnu.org/cgit/bash.git
- group: company
  title: Download
  type: Website
  url: https://ftp.gnu.org/gnu/bash/
- group: commercial
  title: GPL v3 License
  type: License
  url: https://www.gnu.org/licenses/gpl-3.0.html
- group: company
  title: Google Shell Style Guide
  type: Website
  url: https://google.github.io/styleguide/shellguide.html
- group: company
  title: Awesome Bash
  type: Website
  url: https://github.com/awesome-lists/awesome-bash
- group: company
  title: Bug Tracker
  type: Website
  url: https://savannah.gnu.org/bugs/?group=bash
- group: company
  title: Chet Ramey - Bash Maintainer
  type: Website
  url: https://tiswww.case.edu/php/chet/bash/bashtop.html
- group: other
  title: Project Info
  type: ProjectInfo
  url: ''
created: '2024-01-01'
description: GNU Bash (Bourne Again SHell) is the default Unix shell and command-line interpreter on most Linux distributions and macOS. Developed by Brian Fox for the GNU Project as a free replacement for the Bourne shell, Bash provides a rich scripting language with variables, control structures, functions, I/O redirection, job control, and process management. Bash scripts are the foundational automation tool for system administration, CI/CD pipelines, DevOps tooling, and software build systems.
features:
- description: Core built-in commands (cd, echo, read, test, export, alias) executed without forking.
  name: Built-in Commands
- description: Full scripting language with variables, arrays, conditionals, loops, and functions.
  name: Shell Scripting
- description: String manipulation, pattern matching, and variable substitution via parameter expansion.
  name: Parameter Expansion
- description: Redirect stdin, stdout, stderr to files, devices, and between processes with pipes.
  name: I/O Redirection
- description: Background and foreground process management with fg, bg, jobs, and signals.
  name: Job Control
- description: Integer arithmetic via $(()) and let built-in for numeric computation in scripts.
  name: Arithmetic Expansion
- description: Treat command output as a file using process substitution for pipeline flexibility.
  name: Process Substitution
- description: Command-line editing with history, completion, and key bindings via GNU Readline.
  name: Readline Integration
- description: Indexed and associative arrays for complex data structures in shell scripts.
  name: Array Support
- description: Generate arbitrary strings and file lists via brace expansion patterns.
  name: Brace Expansion
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bash.png
integrations:
- name: curl
- name: grep
- name: awk
- name: sed
- name: jq
- name: make
- name: ssh
- name: rsync
layout: provider
modified: '2026-04-21'
name: Bash Shell
nav: Providers
network: true
overview: 'Bash Shell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Bash, Command Line, DevOps, and Linux.


  Bash Shell''s developer surface includes documentation and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bash/bash-2026-06-20T173028.png
security:
- kind: domain-security
  name: Bash Shell Domain Security
  slug: bash-domain-security
  summary_line: DMARC
slug: bash
tags:
- Automation
- Bash
- Command Line
- DevOps
- Linux
- Scripting
- Shell
- Unix
use_cases:
- description: Automate system tasks, user management, log rotation, and maintenance scripts.
  name: System Administration
- description: Build, test, and deploy scripts in GitHub Actions, GitLab CI, Jenkins, and CircleCI.
  name: CI/CD Pipelines
- description: Infrastructure provisioning, configuration management, and deployment orchestration.
  name: DevOps Automation
- description: Text processing pipelines using grep, awk, sed, and shell pipelines.
  name: Data Processing
- description: HTTP API calls with curl and response parsing for automation and testing.
  name: API Scripting
- description: Bulk file operations, directory traversal, and file transformation scripts.
  name: File Management
- description: Manage environment variables, PATH, and shell configuration via .bashrc and .profile.
  name: Environment Management
website: https://www.gnu.org/software/bash/
---
