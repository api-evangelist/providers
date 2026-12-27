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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Stamus Networks Agentic Access
  operation_count: 15
  slug: stamus-networks-agentic-access
  summary_line: 15 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The REST API provides a way to interact with Clear NDR Central Server (CNCS) and registered Probes programmatically through HTTP requests using JSON format, authenticated with a per-user token sent in
  name: Clear NDR Central Server REST API
  slug: clear-ndr-rest-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: The compose API from Stamus Networks, for compose.
  name: Stamus Networks Compose API
  slug: stamus-networks-compose-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: The config API from Stamus Networks, for config.
  name: Stamus Networks Config API
  slug: stamus-networks-config-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: The example API from Stamus Networks, for example.
  name: Stamus Networks Example API
  slug: stamus-networks-example-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: The logs API from Stamus Networks, for logs.
  name: Stamus Networks Logs API
  slug: stamus-networks-logs-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: The reboot API from Stamus Networks, for reboot.
  name: Stamus Networks Reboot API
  slug: stamus-networks-reboot-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: The upload API from Stamus Networks, for upload.
  name: Stamus Networks Upload API
  slug: stamus-networks-upload-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/stamus-networks/agentic-access/stamus-networks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stamus-networks-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stamus-networks/rules/stamus-networks-rules.yml
  title: ''
  type: Spectral
  url: rules/stamus-networks-rules.yml
- group: design
  href: https://artifacts.apis.io/stamus-networks/vocabulary/stamus-networks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stamus-networks-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stamus-networks/data-model/stamus-networks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stamus-networks-data-model.yml
- group: design
  href: https://artifacts.apis.io/stamus-networks/errors/stamus-networks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stamus-networks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stamus-networks/conformance/stamus-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stamus-networks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stamus-networks/llms/stamus-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stamus-networks-llms.txt
- group: agent
  href: https://artifacts.apis.io/stamus-networks/well-known/stamus-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stamus-networks-well-known.yml
- group: other
  href: https://artifacts.apis.io/stamus-networks/hosts/stamus-networks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stamus-networks-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stamus-networks/authentication/stamus-networks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stamus-networks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stamus-networks/security/stamus-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stamus-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stamus-networks.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stamus-networks.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stamus-networks.com/42.2.0/developer-corner/rest-api.html
- group: company
  title: ''
  type: Blog
  url: https://www.stamus-networks.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.stamus-networks.com/support/
- group: operate
  title: ''
  type: Contact
  url: https://www.stamus-networks.com/contact-us/
- group: company
  title: ''
  type: About
  url: https://www.stamus-networks.com/about-us/
- group: operate
  title: ''
  type: Community
  url: https://www.stamus-networks.com/stamus-community/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stamus-networks.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StamusNetworks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stamus-networks
created: '2026-12-22'
description: Stamus Networks is a network detection and response (NDR) vendor with offices in Paris, France (Stamus Networks SAS) and Indianapolis, United States (Stamus Networks, Inc.). Its Stamus Clear platform (Clear Detect, Clear Analyst, Clear Comply) turns network activity into actionable evidence for security teams, and is built on the open-source Suricata detection engine, whose foundation its founders help govern. Product documentation, including a developer corner with a REST API reference, is published at docs.stamus-networks.com.
image: https://www.stamus-networks.com/wp-content/uploads/2026/10/stamus-favicon-1.svg
layout: provider
modified: '2026-12-24'
name: Stamus Networks
nav: Providers
network: true
overview: 'Stamus Networks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Compose API, Config API, Example API, and 4 more. Tagged areas include Company, Cybersecurity, Network Detection and Response, Threat Detection, and Suricata.


  The Stamus Networks catalog on APIs.io includes 1 Spectral governance ruleset.


  Stamus Networks'' developer surface includes authentication, documentation, API reference, engineering blog, support, and 17 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Stamus Networks API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: stamus-networks-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 44.6
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stamus Networks Authentication
  slug: stamus-networks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stamus Networks Domain Security
  slug: stamus-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stamus-networks
tags:
- Company
- Cybersecurity
- Network Detection and Response
- Threat Detection
- Suricata
- Network Security
website: https://www.stamus-networks.com
---
