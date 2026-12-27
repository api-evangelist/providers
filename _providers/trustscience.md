---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/trustscience/conformance/trustscience-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustscience-conformance.yml
- group: auth
  href: https://artifacts.apis.io/trustscience/well-known/trustscience-trustscience-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustscience-trustscience-security.txt
- group: auth
  href: https://artifacts.apis.io/trustscience/well-known/trustscience-api-atlassian-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustscience-api-atlassian-net-security.txt
- group: agent
  href: https://artifacts.apis.io/trustscience/well-known/trustscience-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustscience-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustscience/hosts/trustscience-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trustscience-hosts.yml
- group: build
  href: https://artifacts.apis.io/trustscience/integrations/trustscience-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trustscience-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trustscience/vendors/trustscience-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trustscience-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://trustscience.com/news/press-releases/soc2-type2
- group: other
  title: ''
  type: Leadership
  url: https://trustscience.com/team
- group: auth
  href: https://artifacts.apis.io/trustscience/security/trustscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustscience.com/
- group: company
  title: ''
  type: Blog
  url: https://trustscience.com/blog
- group: operate
  title: ''
  type: Support
  url: https://trustscience.atlassian.net/servicedesk/customer/portal/5
- group: operate
  title: ''
  type: Contact
  url: https://trustscience.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustscience.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustscience.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trustscience.com/blog/trust-science-successfully-completes-soc2-type-2-audit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trust-science/
- group: other
  title: ''
  type: X
  url: https://x.com/trustscience
- group: other
  title: ''
  type: Source
  url: https://equityzen.com/company/trustscience
coverage:
  checked: '2026-12-24'
  detail: Trust Science markets API-based scoring (T-Score, Credit Bureau+) delivered through lender integrations such as Inovatec, but publishes no developer portal or contract; its only technical surfaces are the Trust Console customer app at console.trustscience.com and a support knowledge base at support.trustscience.com that redirects to a HubSpot member login, and api.trustscience.com does not resolve.
  evidence:
  - status: 200
    url: https://trustscience.com/
  - status: 200
    url: https://console.trustscience.com/
  - status: 200
    url: https://support.trustscience.com/
  - status: 403
    url: https://trustscience.com/mcp
  reason: customer-only-docs
  state: gated
created: '2026-12-24'
description: Trust Science (www.TrustScience.com Inc., Edmonton, Alberta, Canada) is a credit decisioning and risk assessment company whose explainable AI helps lenders find creditworthy borrowers that traditional scores miss. Its products include Credit Bureau+ (traditional, alternative and proprietary credit data with real-time bureau pulls and fraud detection), the patented T-Score credit scoring technology and CashFlow+, serving auto lenders and installment and single-repayment lenders across North America. The company reports SOC 2 Type 2 compliance. No public developer portal or API documentation was found on its site.
image: https://trustscience.com/hubfs/RGB%20logo%20TrustScience-01-2.png
layout: provider
modified: '2026-12-24'
name: Trust Science
nav: Providers
network: true
overview: 'Trust Science is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit Scoring, Credit Decisioning, Artificial Intelligence, and Lending.


  Trust Science''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Trust Science Plans Pricing
  plan_count: 0
  slug: trustscience-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Trust Science Rate Limits
  slug: trustscience-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 9.5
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
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trust Science Domain Security
  slug: trustscience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trustscience
tags:
- Company
- Credit Scoring
- Credit Decisioning
- Artificial Intelligence
- Lending
- Risk Assessment
- Fraud Prevention
- Financial Services
- Fintech
website: https://trustscience.com/
---
