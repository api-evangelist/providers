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
- group: docs
  title: ''
  type: Documentation
  url: https://wayhome.co.uk/docs/prs-membership-certificate.pdf
- group: auth
  title: ''
  type: Security
  url: https://wayhome.co.uk/security-policy.html
- group: auth
  href: https://artifacts.apis.io/unmortgage-com/well-known/unmortgage-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unmortgage-com-security.txt
- group: agent
  href: https://artifacts.apis.io/unmortgage-com/well-known/unmortgage-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unmortgage-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unmortgage-com/hosts/unmortgage-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unmortgage-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unmortgage-com/vendors/unmortgage-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unmortgage-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://wayhome.co.uk/
- group: auth
  href: https://artifacts.apis.io/unmortgage-com/security/unmortgage-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unmortgage-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unmortgage-com/security/unmortgage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unmortgage-com-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://wayhome.co.uk/blog
- group: company
  title: ''
  type: Newsroom
  url: https://wayhome.co.uk/press
- group: start
  title: ''
  type: Login
  url: https://wayhome.co.uk/auth
- group: operate
  title: ''
  type: FAQ
  url: https://wayhome.co.uk/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wayhome.co.uk/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wayhome.co.uk/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wayhomeuk
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wayhomeuk
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wayhome.co.uk/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: wayhome.co.uk (where www.unmortgage.com redirects) is a consumer Deposit Bridge home-ownership site with a customer sign-in only; /developers, /api and /llms.txt all 404 and no spec, SDK, GitHub org or developer docs exist.
  evidence:
  - status: 200
    url: https://www.unmortgage.com/
  - status: 404
    url: https://wayhome.co.uk/developers
  - status: 404
    url: https://wayhome.co.uk/api
  - status: 404
    url: https://wayhome.co.uk/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Wayhome is a UK home-ownership company, the trading name of the Unmortgage Group (Unmortgage Ltd, London), backed by Anthemis. Its Deposit Bridge product lets aspiring homeowners move into a new-build home with 1% upfront and a fixed monthly payment, then buy the home from Wayhome after five years with a head start; it also offers rent-to-own and halal mortgage alternatives. Wayhome runs a consumer website and customer sign-in and publishes no public API or developer program.
image: https://wayhome.co.uk/opengraph-image.png
layout: provider
modified: '2026-12-24'
name: Wayhome
nav: Providers
network: true
overview: 'Wayhome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Homeownership, Mortgage, and Fintech.


  Wayhome''s developer surface includes documentation, engineering blog, FAQ, and 15 more developer resources.'
plans:
- name: Wayhome Plans Pricing
  plan_count: 0
  slug: unmortgage-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Wayhome Rate Limits
  slug: unmortgage-com-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 15.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wayhome Domain Security
  slug: unmortgage-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wayhome Vulnerability Disclosure
  slug: unmortgage-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unmortgage-com
tags:
- Company
- Real Estate
- Homeownership
- Mortgage
- Fintech
- PropTech
- United Kingdom
website: https://wayhome.co.uk/
---
