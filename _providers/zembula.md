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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/zembula/plans/zembula-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zembula-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.zembula.com/security/
- group: design
  href: https://artifacts.apis.io/zembula/lifecycle/zembula-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zembula-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zembula/conformance/zembula-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zembula-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zembula/llms/zembula-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zembula-llms.txt
- group: other
  href: https://artifacts.apis.io/zembula/hosts/zembula-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zembula-hosts.yml
- group: build
  href: https://artifacts.apis.io/zembula/integrations/zembula-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zembula-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zembula/vendors/zembula-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zembula-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zembula/security/zembula-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zembula-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zembula/security/zembula-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zembula-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zembula/security/zembula-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zembula-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zembula.com/
- group: company
  title: ''
  type: Blog
  url: https://www.zembula.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zembula.com/price/
- group: operate
  title: ''
  type: Support
  url: https://www.zembula.com/contact-us/
- group: build
  title: ''
  type: Integrations
  url: https://www.zembula.com/integrations/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zembula.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.zembula.com/
- group: auth
  title: ''
  type: Security
  url: https://www.zembula.com/security/
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.zembula.com/vulnerability-disclosure-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zembula.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zembula.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zembula
- group: other
  title: ''
  type: X
  url: https://x.com/zembulations
created: '2026-12-02'
description: Zembula is a real-time personalization platform for marketing content. It renders personalized images and content blocks at open time for email (smart banners, triggered heroes, product grids, product highlights), mobile in-app images, RCS messaging, website blocks and advertising creative, and adds offer management, built-in holdout testing, integrations with existing marketing platforms and an AI worker agent called D.A.V.E. Zembula publishes a public status page and a trust center.
image: https://www.zembula.com/wp-content/uploads/2026/11/Zembula_OpenGraph_Default_1200x630.jpg
layout: provider
modified: '2026-12-22'
name: Zembula
nav: Providers
network: true
overview: 'Zembula is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personalization, Email Marketing, Marketing Technology, and Real-Time Content.


  Zembula''s developer surface includes engineering blog, pricing, support, and 21 more developer resources.'
plans:
- name: Zembula Plans Pricing
  plan_count: 2
  slug: zembula-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Zembula Rate Limits
  slug: zembula-rate-limits
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 21.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zembula Domain Security
  slug: zembula-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zembula Vulnerability Disclosure
  slug: zembula-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Zembula Trust Center
  slug: zembula-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: zembula
tags:
- Company
- Personalization
- Email Marketing
- Marketing Technology
- Real-Time Content
- Retail
- Advertising
website: https://www.zembula.com/
---
