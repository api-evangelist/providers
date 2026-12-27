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
- description: API for FormaPortal platform, providing access to portal management features.
  name: FormaPortal API
  slug: formaportal-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/formaportal-com/plans/formaportal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formaportal-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/formaportal-com/llms/formaportal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formaportal-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/formaportal-com/well-known/formaportal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formaportal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formaportal-com/hosts/formaportal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formaportal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formaportal-com/vendors/formaportal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formaportal-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.formaportal.com/terms-of-use
- group: start
  href: https://app.formaportal.com/register
  title: ''
  type: SignUp
  url: https://app.formaportal.com/register?utm_source=website&utm_medium=website&utm_campaign=home&utm_content=navbar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.formaportal.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.formaportal.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.formaportal.com/blog
- group: auth
  href: https://artifacts.apis.io/formaportal-com/security/formaportal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formaportal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.formaportal.com/
coverage:
  checked: '2026-11-08'
  detail: OpenAPI endpoint returns HTML login page, no machine‑readable spec available.
  evidence:
  - status: 200
    url: https://app.formaportal.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FormaPortal provides private, no-code GDPR‑compliant portal software that lets businesses set up branded client, investor, and member portals on their own domain without extensive development. The platform offers customizable access controls, secure data handling, and a user‑friendly interface for managing members, clients, and investors, ensuring compliance and privacy.
image: https://www.formaportal.com/opengraph-image?25dce4dfe1b28291
layout: provider
modified: '2026-11-08'
name: FormaPortal
nav: Providers
network: true
overview: 'FormaPortal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Portal, GDPR, No-Code, and Software-as-a-Service.


  FormaPortal''s developer surface includes signup flow, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: FormaPortal Plans Pricing
  plan_count: 4
  slug: formaportal-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formaportal-com/formaportal-com-2026-12-08T210452.png
security:
- kind: domain-security
  name: FormaPortal Domain Security
  slug: formaportal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formaportal-com
tags:
- Company
- Portal
- GDPR
- No-Code
- Software-as-a-Service
website: https://www.formaportal.com/
---
