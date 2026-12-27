---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''http://transcriptic.com'', ''status'': 301, ''note'': ''declared website redirects to https://strateos.com/ — a different registrable domain (transcriptic.com -> strateos.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JSON:API-compliant REST API for the Transcriptic / Strateos robotic cloud lab — organizations, projects, runs, datasets, containers and aliquots, plus Autoprotocol experiment submission. Authenticates
  name: Transcriptic / Strateos REST API
  slug: transcriptic-strateos-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: http://transcriptic.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.strateos.com
- group: docs
  title: ''
  type: Documentation
  url: https://transcriptic.readthedocs.io/en/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.strateos.com/docs/getting-started-with-the-cli
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strateos
- group: start
  title: ''
  type: Login
  url: https://secure.strateos.com
- group: build
  href: https://artifacts.apis.io/transcriptic/packages/transcriptic-packages.yml
  title: ''
  type: Packages
  url: packages/transcriptic-packages.yml
- group: build
  href: https://artifacts.apis.io/transcriptic/packages/transcriptic-packages.yml
  title: ''
  type: SDKs
  url: packages/transcriptic-packages.yml
- group: build
  href: https://artifacts.apis.io/transcriptic/cli/transcriptic-cli.yml
  title: ''
  type: CLI
  url: cli/transcriptic-cli.yml
- group: auth
  href: https://artifacts.apis.io/transcriptic/authentication/transcriptic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcriptic-authentication.yml
- group: design
  href: https://artifacts.apis.io/transcriptic/conventions/transcriptic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transcriptic-conventions.yml
- group: design
  href: https://artifacts.apis.io/transcriptic/conformance/transcriptic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcriptic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/transcriptic/security/transcriptic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcriptic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/transcriptic/llms/transcriptic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcriptic-llms.txt
created: '2026-07-17'
description: 'Transcriptic is a robotic cloud laboratory for the life sciences, now operating as Strateos following a merger with 3Scan. It lets researchers design, submit and run wet-lab biology experiments remotely on automated robotic infrastructure: experiments are specified in Autoprotocol (an open JSON standard) and submitted to a JSON:API-compliant REST API at https://secure.strateos.com, where organizations, projects, runs, datasets, containers and aliquots are managed programmatically and the resulting datasets are fetched back for analysis. Transcriptic publishes an official Python client library and command-line interface (TxPy, `pip install transcriptic`), with Jupyter-notebook integration, and was backed by GV.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transcriptic.png
layout: provider
modified: '2026-07-21'
name: Transcriptic
nav: Providers
network: true
overview: 'Transcriptic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Laboratory Automation, Cloud Lab, and Drug Discovery.


  Transcriptic''s developer surface includes documentation, getting-started guide, CLI, authentication, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 12.1
      score: 9.1
      weight: 0.15
    base: 21.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 47.7
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 21.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transcriptic/transcriptic-2026-09-02T164123.png
security:
- kind: authentication
  name: Transcriptic Authentication
  slug: transcriptic-authentication
  summary_line: apiKey/http/custom-signature · 4 schemes
- kind: domain-security
  name: Transcriptic Domain Security
  slug: transcriptic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: transcriptic
tags:
- Company
- Life Sciences
- Laboratory Automation
- Cloud Lab
- Drug Discovery
- Biotechnology
- REST API
- JSON:API
- Autoprotocol
website: http://transcriptic.com
---
