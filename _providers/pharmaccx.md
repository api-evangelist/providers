---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ccx.tech/press
- group: auth
  href: https://artifacts.apis.io/pharmaccx/security/pharmaccx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pharmaccx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ccx.tech/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ccx.tech/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://marketaccess.ccxterminal.com/login
- group: operate
  title: ''
  type: Support
  url: mailto:support@ccx.tech
- group: other
  href: https://artifacts.apis.io/pharmaccx/privacy/pharmaccx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pharmaccx-privacy-policy.yml
created: '2026-07-17'
description: 'PharmaCCX, operating as CCX (Contingent Commitment Exchange), is a digital market-access and pricing software company for the pharmaceutical industry, serving pharma manufacturers, payers, and health systems. Its enterprise platform provides a single source of truth for global pricing strategy and contract management through three products: CCX Planning (contract scenario planning, modeling, and analysis), Deal Admin (contract administration and pharma-payer coordination), and CCX Digital Negotiation (an invite-only deal negotiation tool). The platform is delivered as an invite-only enterprise SaaS terminal (marketaccess.ccxterminal.com) with Terminal and Sandbox environments; no public developer API, documentation, or portal is published as of this profiling.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pharmaccx.png
layout: provider
modified: '2026-10-06'
name: PharmaCCX
nav: Providers
network: true
overview: 'PharmaCCX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmaceuticals, Market Access, and Pricing.


  PharmaCCX''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.08
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pharmaccx/pharmaccx-2026-09-02T151131.png
security:
- kind: domain-security
  name: PharmaCCX Domain Security
  slug: pharmaccx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pharmaccx
tags:
- Company
- Healthcare
- Pharmaceuticals
- Market Access
- Pricing
- Payers
- Enterprise Saas
website: https://www.ccx.tech/
---
