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
- description: API documented on the help site, but no machine‑readable contract was found.
  name: Maroo API
  slug: maroo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/maroo-us/plans/maroo-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maroo-us-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/maroo-us/llms/maroo-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maroo-us-llms.txt
- group: auth
  href: https://artifacts.apis.io/maroo-us/well-known/maroo-us-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maroo-us-help-security.txt
- group: agent
  href: https://artifacts.apis.io/maroo-us/well-known/maroo-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maroo-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/maroo-us/hosts/maroo-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maroo-us-hosts.yml
- group: other
  href: https://artifacts.apis.io/maroo-us/vendors/maroo-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maroo-us-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.maroo.us/en/articles/15880076-complete-your-stripe-setup
- group: docs
  title: ''
  type: Documentation
  url: https://dev.maroo.us/
- group: auth
  href: https://artifacts.apis.io/maroo-us/security/maroo-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maroo-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maroo.us/
- group: company
  title: ''
  type: Blog
  url: https://www.maroo.us/blog/wedding-loans
- group: commercial
  title: ''
  type: Pricing
  url: https://www.maroo.us/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maroo.us/privacy
- group: operate
  title: ''
  type: Support
  url: https://help.maroo.us/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maroo.us/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.maroo.us/api/mcp
  - status: 401
    url: https://dev.maroo.us/api/mcp
  - status: 200
    url: https://maroo.us/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Maroo provides an all‑in‑one business management platform for wedding and event businesses, offering CRM, contracts, invoicing, payments, and integrations with tools like QuickBooks. The service supports lead capture, quoting, invoicing, contractor payments, and financial reporting, targeting photographers, planners, venues, caterers, and other event professionals. Over 15,000 businesses use Maroo to streamline operations, reduce processing fees, and manage finances in a single dashboard.
image: https://cdn.prod.website-files.com/62fbc85bce21a7181c623e42/66a22a0b98a477d08d3f3454_Meta%20image%203.png
layout: provider
modified: '2026-11-17'
name: Maroo
nav: Providers
network: true
overview: 'Maroo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Management, CRM, Payments, Invoicing, and Event Industry.


  Maroo''s developer surface includes getting-started guide, documentation, engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: Maroo Plans Pricing
  plan_count: 3
  slug: maroo-us-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 22.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maroo-us/maroo-us-2026-12-08T230233.png
security:
- kind: domain-security
  name: Maroo Domain Security
  slug: maroo-us-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: maroo-us
tags:
- Business Management
- CRM
- Payments
- Invoicing
- Event Industry
website: https://maroo.us/
---
