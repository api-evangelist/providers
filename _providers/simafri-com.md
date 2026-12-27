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
api_count: 1
apis:
- description: API documented at Simafri developer docs. No machine-readable contract found.
  name: Simafri API
  slug: simafri-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/simafri-com/llms/simafri-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simafri-com-llms.txt
- group: other
  href: https://artifacts.apis.io/simafri-com/hosts/simafri-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simafri-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/simafri-com/vendors/simafri-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simafri-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.simafri.com/en/login
- group: auth
  href: https://artifacts.apis.io/simafri-com/security/simafri-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simafri-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simafri.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.simafri.com/en/
- group: operate
  title: ''
  type: Support
  url: https://my.simafri.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simafri.com/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simafri.com/en/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simafri
coverage:
  checked: '2026-11-24'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.simafri.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Simafri is the guardian of its customers' online services. Since 2012, its administrators watch over VPS servers, web hosting, professional email and websites, applying security updates and responding at the first signal, so businesses can focus on their work. The company offers managed VPS, a suite of email and collaboration tools, cybersecurity services, website creation, ERP solutions, custom software, and AI agents for business.
image: https://www.simafri.com/assets/img/simafri-sigle-fondblanc-2048x2048px.png
layout: provider
modified: '2026-11-24'
name: Simafri
nav: Providers
network: true
overview: 'Simafri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Managed Service, Cybersecurity, and Cloud.


  Simafri''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simafri Domain Security
  slug: simafri-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: simafri-com
tags:
- Hosting
- Managed Service
- Cybersecurity
- Cloud
website: https://www.simafri.com/en/
---
