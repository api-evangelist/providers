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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.assent.com/
- group: agent
  href: https://artifacts.apis.io/assent/llms/assent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assent-llms.txt
- group: agent
  href: https://artifacts.apis.io/assent/well-known/assent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assent-well-known.yml
- group: other
  href: https://artifacts.apis.io/assent/hosts/assent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assent-hosts.yml
- group: other
  href: https://artifacts.apis.io/assent/vendors/assent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assent-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.assent.com/
- group: auth
  title: ''
  type: Security
  url: https://www.assent.com/company/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.assent.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.assent.com/capabilities/platform/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.assent.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.assent.com/company/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://www.assent.com/resources/guides/csrd-readiness-report/
- group: company
  title: ''
  type: Blog
  url: https://www.assent.com/blog/
- group: auth
  href: https://artifacts.apis.io/assent/security/assent-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/assent-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/assent/security/assent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.assent.com/
- group: other
  title: ''
  type: Image
  url: https://www.assent.com/wp-content/uploads/2026/02/Assent_VideoThumbnail-e1645806685238.webp
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: DNS error (could not resolve host)
    url: https://api.assent.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Assent provides product intelligence data to support compliance, sustainability, and responsible sourcing across global supply chains. Their platform offers solutions for REACH, RoHS, TSCA, ESG reporting, and trade compliance, delivering deep supply chain transparency and data-driven insights to help companies meet regulatory requirements and sustainability goals.
image: https://www.assent.com/wp-content/uploads/2026/02/Assent_VideoThumbnail-e1645806685238.webp
layout: provider
modified: '2026-11-09'
name: Assent
nav: Providers
network: true
overview: 'Assent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Product Compliance, Sustainability, Trade Compliance, Supply Chain Management, and Manufacturing.


  Assent''s developer surface includes pricing, documentation, engineering blog, and 14 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 17.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assent/assent-2026-12-08T193048.png
security:
- kind: domain-security
  name: Assent Domain Security
  slug: assent-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: Assent Trust Center
  slug: assent-trust-center
  summary_line: SOC 2, ISO 27001
slug: assent
tags:
- Product Compliance
- Sustainability
- Trade Compliance
- Supply Chain Management
- Manufacturing
- ESG
- Regulatory Reporting
website: https://www.assent.com/
---
