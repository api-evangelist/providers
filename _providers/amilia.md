---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/amilia/plans/amilia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amilia-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amilia/llms/amilia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amilia-llms.txt
- group: auth
  href: https://artifacts.apis.io/amilia/well-known/amilia-university-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amilia-university-security.txt
- group: auth
  href: https://artifacts.apis.io/amilia/well-known/amilia-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amilia-help-security.txt
- group: agent
  href: https://artifacts.apis.io/amilia/well-known/amilia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amilia-well-known.yml
- group: other
  href: https://artifacts.apis.io/amilia/hosts/amilia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amilia-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.amilia.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amilia.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.amilia.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.amilia.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.amilia.com/en/articles/3566537-subscription-setup-legacy-version
- group: auth
  href: https://artifacts.apis.io/amilia/security/amilia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amilia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amilia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.amilia.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.amilia.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amilia.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.amilia.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.amilia.com
- group: company
  title: ''
  type: About
  url: https://www.amilia.com/about
- group: other
  href: https://artifacts.apis.io/amilia/privacy/amilia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amilia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amilia/compliance/amilia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amilia-compliance.yml
coverage:
  checked: '2026-10-27'
  detail: Amilia provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.amilia.com/
  reason: no-developer-program
  state: none
created: '2026-10-27'
description: Amilia provides online registration, membership management, and facility rental software for recreation and community organizations. Their platform supports multi‑location programs, payments, AI‑enhanced features, and integrates with accounting systems, helping nonprofits, schools, and parks manage members, events, and facilities efficiently.
image: https://s3.ca-central-1.amazonaws.com/amiliacraftcmsmtl/media/images/opengraph/Amilia-opengraph-website-2022.jpg
layout: provider
modified: '2026-10-27'
name: Amilia
nav: Providers
network: true
overview: 'Amilia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Membership, Recreation, and Facilities.


  Amilia''s developer surface includes getting-started guide, documentation, engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: Amilia Plans Pricing
  plan_count: 3
  slug: amilia-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 19.5
      score: 20.8
      weight: 0.15
    base: 29.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amilia/amilia-2026-11-03T120813.png
security:
- kind: domain-security
  name: Amilia Domain Security
  slug: amilia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amilia
tags:
- Company
- Software
- Membership
- Recreation
- Facilities
- Payments
website: https://amilia.com/
---
