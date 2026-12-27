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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://www.onepay.com/help-center/articles/security-at-onepay
- group: auth
  href: https://artifacts.apis.io/onefinance-com/security/onefinance-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onefinance-com-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.onepay.com/status
- group: design
  href: https://artifacts.apis.io/onefinance-com/lifecycle/onefinance-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onefinance-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/onefinance-com/llms/onefinance-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onefinance-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/onefinance-com/well-known/onefinance-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onefinance-com-security.txt
- group: auth
  href: https://artifacts.apis.io/onefinance-com/well-known/onefinance-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onefinance-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/onefinance-com/well-known/onefinance-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onefinance-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onefinance-com/hosts/onefinance-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onefinance-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/onefinance-com/integrations/onefinance-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onefinance-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onefinance-com/vendors/onefinance-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onefinance-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.onepay.com/
- group: auth
  href: https://artifacts.apis.io/onefinance-com/security/onefinance-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onefinance-com-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.onepay.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.onepay.com/press
- group: operate
  title: ''
  type: Support
  url: https://www.onepay.com/help-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onepay.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onepay.com/legal/privacy-policies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/joinonepay/
coverage:
  checked: '2026-12-23'
  detail: OnePay (onefinance.com redirects to www.onepay.com) is a consumer banking app with no developer portal, API reference or published contract; /developers returns 404, api.onefinance.com answers only "OK" at its root, and its llms.txt and rates.json describe consumer products and fees, not an API.
  evidence:
  - status: 404
    url: https://www.onepay.com/developers
  - status: 200
    url: https://api.onefinance.com/
  - status: 200
    url: https://www.onepay.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'OnePay (One Finance, Inc.) is a Walmart-backed consumer financial technology company whose mobile app offers banking through Coastal Community Bank or Lead Bank, Members FDIC: a debit and secured Builder Card, high-yield savings, early direct deposit, buy now pay later at Walmart (powered by Klarna), a CashRewards credit card, personal loans through Upgrade, crypto through Zero Hash, investing, IRAs, tax filing and teen and family banking. It also offers OnePay@Work earned wage access for employers, gig platforms and HR tech. OnePay publishes no public developer API; its site serves an llms.txt and a machine-readable rates.json.'
image: https://images.ctfassets.net/e3a511gf6wvh/0ULSOJzwUX4jcd2a0YF7W/3795aa7f6aa92e00e7c91370a94a4ec5/Image.png?w=1200&fm=jpg&q=80
layout: provider
modified: '2026-12-23'
name: OnePay
nav: Providers
network: true
overview: 'OnePay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Mobile Banking, and Payments.


  OnePay''s developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: OnePay Plans Pricing
  plan_count: 0
  slug: onefinance-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: OnePay Rate Limits
  slug: onefinance-com-rate-limits
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OnePay Domain Security
  slug: onefinance-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: OnePay Vulnerability Disclosure
  slug: onefinance-com-vulnerability-disclosure
  summary_line: contact published
slug: onefinance-com
tags:
- Company
- Fintech
- Banking
- Mobile Banking
- Payments
- Buy Now Pay Later
- Credit Building
- Consumer Finance
website: https://www.onepay.com/
---
