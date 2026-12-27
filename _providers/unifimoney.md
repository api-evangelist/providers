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
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/unifimoney/conformance/unifimoney-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unifimoney-conformance.yml
- group: other
  href: https://artifacts.apis.io/unifimoney/hosts/unifimoney-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unifimoney-hosts.yml
- group: build
  href: https://artifacts.apis.io/unifimoney/integrations/unifimoney-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unifimoney-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unifimoney/vendors/unifimoney-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unifimoney-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unifimoney
- group: auth
  href: https://artifacts.apis.io/unifimoney/security/unifimoney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unifimoney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unifimoney.com/
- group: company
  title: ''
  type: Blog
  url: https://www.unifimoney.com/blog
- group: company
  title: ''
  type: News
  url: https://www.unifimoney.com/news
- group: company
  title: ''
  type: About
  url: https://www.unifimoney.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.unifimoney.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.unifimoney.com/faq
- group: auth
  title: ''
  type: Compliance
  url: https://www.unifimoney.com/soc2
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unifimoney.com/legal-information/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unifimoney.com/legal-information/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unifimoney
created: '2026-12-24'
description: Unifimoney is an Austin, Texas fintech offering an investment platform as a service for community banks and credit unions. It lets financial institutions embed digital investing inside their existing digital banking experience, including robo advisory portfolios, self-directed commission-free trading of U.S. stocks and ETFs with fractional investing, precious metals ETFs and digital assets, integrating with digital banking providers so account holders can invest without leaving the institution they trust. It operates an SEC-registered investment adviser (Unifimoney RIA) and publishes a SOC 2 compliance page.
image: https://cdn.prod.website-files.com/5f4e5d12d2aa66dc46fd603b/63be0550464ebdc2d8b81a8f_unifimoney-logo.png
layout: provider
modified: '2026-12-24'
name: Unifimoney
nav: Providers
network: true
overview: 'Unifimoney is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Banking, and Credit Union.


  Unifimoney''s developer surface includes engineering blog, product news, support, and 13 more developer resources.'
plans:
- name: Unifimoney Plans Pricing
  plan_count: 0
  slug: unifimoney-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Unifimoney Rate Limits
  slug: unifimoney-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 20.4
      score: 16.2
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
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
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unifimoney Domain Security
  slug: unifimoney-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unifimoney
tags:
- Company
- Fintech
- Investing
- Banking
- Credit Union
- Robo-Advisory
- Wealth Management
- Digital Assets
website: https://www.unifimoney.com/
---
