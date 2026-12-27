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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Viirtue offers a white‑label VoIP and AI‑driven voice platform for telecom MSPs. The API reference is documented at the developer portal.
  name: Viirtue API
  slug: viirtue-api
artifact_total: 2
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.viirtue.com/
- group: agent
  href: https://artifacts.apis.io/viirtue/llms/viirtue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viirtue-llms.txt
- group: agent
  href: https://artifacts.apis.io/viirtue/well-known/viirtue-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viirtue-well-known.yml
- group: other
  href: https://artifacts.apis.io/viirtue/hosts/viirtue-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viirtue-hosts.yml
- group: other
  href: https://artifacts.apis.io/viirtue/vendors/viirtue-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/viirtue-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.viirtue.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Viirtue
- group: auth
  href: https://artifacts.apis.io/viirtue/security/viirtue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viirtue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.viirtue.com
- group: operate
  title: ''
  type: Support
  url: https://viirtue.com/support/
- group: company
  title: ''
  type: Blog
  url: https://viirtue.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viirtue.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viirtue.com/terms-of-service/
coverage:
  checked: '2026-12-25'
  detail: Developer portal provides documentation but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after exhaustive probing.
  evidence:
  - status: 0
    url: https://api.viirtue.com/openapi.json
  - status: 0
    url: https://api.viirtue.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Viirtue provides white‑label VoIP, UCaaS and AI‑driven voice solutions for managed service providers. Their platform offers hosted PBX, SIP trunking, cloud fax, and AI voice agents that can be customized and scaled. Viirtue also supplies an AI Connector (MCP) enabling real‑time query of call data. The company targets telecom MSPs seeking to deliver branded communications services with advanced analytics and automation.
image: https://viirtue.com/wp-content/uploads/2026/01/viirtue-home.webp
layout: provider
modified: '2026-12-24'
name: Viirtue
nav: Providers
network: true
overview: 'Viirtue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include VoIP, UCaaS, Artificial Intelligence, MSP, and Telecommunications.


  Viirtue''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.36
      facet: regulatory
      mean: 20.4
      score: 11.3
      weight: 0.15
    base: 15.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Viirtue Domain Security
  slug: viirtue-domain-security
  summary_line: TLSv1.3 · DMARC
slug: viirtue
tags:
- VoIP
- UCaaS
- Artificial Intelligence
- MSP
- Telecommunications
website: https://www.viirtue.com
---
