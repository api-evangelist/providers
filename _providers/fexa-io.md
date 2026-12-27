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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Fexa facilities and HVAC/R management platform
  name: Fexa API
  slug: fexa-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.fexa.io/
- group: agent
  href: https://artifacts.apis.io/fexa-io/llms/fexa-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fexa-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/fexa-io/well-known/fexa-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fexa-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fexa-io/hosts/fexa-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fexa-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fexa-io/vendors/fexa-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fexa-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fexa-io/security/fexa-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fexa-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fexa-io/security/fexa-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fexa-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fexa.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fexa.io/documentation-support/
- group: commercial
  title: ''
  type: Pricing
  url: https://fexa.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://fexa.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://fexa.io/documentation-support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fexa.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fexa.io/privacy-policy/
coverage:
  checked: '2026-11-09'
  detail: No machine‑readable API specification was found despite a public website and pricing page.
  evidence:
  - status: 200
    url: https://fexa.io/fexa-trakref/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Fexa provides facilities and HVAC/R management software, offering platforms such as FexaCMMS, FexaTrakref, and FexaLink. The company helps businesses manage repairs, vendors, assets, spend, and compliance across multiple locations, leveraging AI for predictive maintenance and analytics. It serves over 1.8M locations, handling billions in facilities budgets, and emphasizes sustainability, customer success, and innovative workflow automation.
image: https://fexa.io/wp-content/uploads/2025/01/TEMPLATE-HS-Gated-Asset-Hero-Image-832x516-3.png
layout: provider
modified: '2026-11-09'
name: Fexa
nav: Providers
network: true
overview: 'Fexa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Facilities, HVAC, Management, Software, and Artificial Intelligence.


  Fexa''s developer surface includes documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Fexa Plans Pricing
  plan_count: 0
  slug: fexa-io-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 17.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fexa Domain Security
  slug: fexa-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Fexa Trust Center
  slug: fexa-io-trust-center
  summary_line: SOC 2
slug: fexa-io
tags:
- Facilities
- HVAC
- Management
- Software
- Artificial Intelligence
website: https://fexa.io/
---
