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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pogo/well-known/pogo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pogo-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.joinpogo.com/
- group: other
  href: https://artifacts.apis.io/pogo/hosts/pogo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pogo-hosts.yml
- group: other
  href: https://artifacts.apis.io/pogo/vendors/pogo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pogo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinpogo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinpogo.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.joinpogo.com/blog
- group: auth
  href: https://artifacts.apis.io/pogo/security/pogo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pogo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pogo/security/pogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pogo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinpogo.com
coverage:
  checked: '2026-12-17'
  detail: No public API documentation or machine‑readable contract was found on any discovered host.
  evidence:
  - status: 200
    url: https://api.joinpogo.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Pogo Technologies provides AI‑powered consumer research platforms that help brands and retailers understand shopper behavior, market trends, and product feedback. Leveraging proprietary data sources such as credit‑card purchases, receipt scans, and app usage, Pogo delivers real‑time insights, audience segmentation, and predictive analytics. The platform supports use cases including brand competitive intelligence, new product testing, creative messaging evaluation, and churn mitigation, serving clients across CPG, retail, financial services, and healthcare sectors.
image: https://cdn.prod.website-files.com/69e0eef4f3e7eab7e39c3318/69f96d27b7086717cc3ca171_2.png
layout: provider
modified: '2026-12-17'
name: Pogo
nav: Providers
network: true
overview: 'Pogo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Consumer Research, Market Insights, and Retail.


  Pogo''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.9
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pogo Domain Security
  slug: pogo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Pogo Trust Center
  slug: pogo-trust-center
  summary_line: SOC 2
slug: pogo
tags:
- Company
- Artificial Intelligence
- Consumer Research
- Market Insights
- Retail
website: https://joinpogo.com
---
