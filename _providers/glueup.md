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
- description: Glueup provides an all‑in‑one association management platform with APIs for memberships, events, communications, and finances.
  name: Glueup API
  slug: glueup-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/glueup/plans/glueup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glueup-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.glueup.com/security
- group: agent
  href: https://artifacts.apis.io/glueup/llms/glueup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glueup-llms.txt
- group: other
  href: https://artifacts.apis.io/glueup/hosts/glueup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glueup-hosts.yml
- group: other
  href: https://artifacts.apis.io/glueup/vendors/glueup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glueup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glueup.com/legal/legal-notice
- group: auth
  title: ''
  type: Security
  url: https://www.glueup.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glueup.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glueup.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.glueup.com/media
- group: start
  title: ''
  type: Login
  url: https://www.glueup.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.glueup.com/guides/recurring-payment-playbook
- group: company
  title: ''
  type: Blog
  url: https://www.glueup.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.glueup.com/blog/member-onboarding-process-strategies
- group: auth
  href: https://artifacts.apis.io/glueup/security/glueup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/glueup-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/glueup/security/glueup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glueup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.glueup.com
created: '2026-12-02'
description: Glueup provides an all‑in‑one association management platform that helps organizations manage memberships, events, communications, finances, and community engagement. The solution combines CRM, event registration, email marketing, member portals, and analytics in a single SaaS product, enabling nonprofits, chambers of commerce, and professional associations to streamline operations and grow their member base. Glueup’s platform also offers AI‑powered assistance, integration capabilities, and customizable pricing plans to suit various organizational needs.
image: https://www.glueup.com/sites/default/files/2023-03/12x6og.jpg
layout: provider
modified: '2026-12-02'
name: Glueup
nav: Providers
network: true
overview: 'Glueup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Associations, Software-as-a-Service, Membership, and Event.


  Glueup''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Glueup Plans Pricing
  plan_count: 3
  slug: glueup-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    base: 27.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glueup/glueup-2026-12-08T212556.png
security:
- kind: domain-security
  name: Glueup Domain Security
  slug: glueup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Glueup Trust Center
  slug: glueup-trust-center
  summary_line: GDPR
slug: glueup
tags:
- Company
- Associations
- Software-as-a-Service
- Membership
- Event
- CRM
website: https://www.glueup.com
---
