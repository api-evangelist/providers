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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to climate risk data and analytics as described in the Guides documentation.
  name: Mitiga Solutions API
  slug: mitiga-solutions-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mitigasolutions/llms/mitigasolutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mitigasolutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/mitigasolutions/well-known/mitigasolutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mitigasolutions-well-known.yml
- group: other
  href: https://artifacts.apis.io/mitigasolutions/hosts/mitigasolutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mitigasolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/mitigasolutions/vendors/mitigasolutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mitigasolutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mitigasolutions.com/terms-energy-early-adopter-program
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mitigasolutions.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mitigasolutions.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.mitigasolutions.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mitigasolutions.com/blog/getting-started-with-climate-risk-reporting
- group: auth
  href: https://artifacts.apis.io/mitigasolutions/security/mitigasolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mitigasolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mitigasolutions.com
coverage:
  checked: '2026-12-16'
  detail: Documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://www.mitigasolutions.com/resources?category=Guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Mitigasolutions provides science‑based climate risk intelligence, offering data and analytics to help businesses, financial services, and real‑estate sectors assess and mitigate climate‑related hazards. Their platform combines proprietary models, extensive data sets, and AI to deliver actionable insights for resilience planning across multiple industries.
image: https://assets-global.website-files.com/651c1360f08599a766df6170/651c37c0ecf64d9a2c94de11_xtreme-weather.png
layout: provider
modified: '2026-12-16'
name: Mitigasolutions
nav: Providers
network: true
overview: 'Mitigasolutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Climate, Risk Management, Data, Analytics, and Sustainability.


  Mitigasolutions'' developer surface includes engineering blog, getting-started guide, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mitigasolutions Domain Security
  slug: mitigasolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mitigasolutions
tags:
- Climate
- Risk Management
- Data
- Analytics
- Sustainability
website: https://www.mitigasolutions.com
---
