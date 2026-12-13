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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.3
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Security product APIs referenced in the security documentation.
  name: DugganUSA Security API
  slug: dugganusa-security-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/dugganusa-com/mcp/dugganusa-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/dugganusa-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dugganusa-com/llms/dugganusa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dugganusa-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/well-known/dugganusa-com-dugganusa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dugganusa-com-dugganusa-security.txt
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/well-known/dugganusa-com-aipmsec-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dugganusa-com-aipmsec-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.dugganusa.com/post/dugganusa-vulnerability-disclosure-policy-and-hall-of-fame
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/well-known/dugganusa-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dugganusa-com-security.txt
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/well-known/dugganusa-com-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dugganusa-com-security-security.txt
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/well-known/dugganusa-com-finops-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dugganusa-com-finops-security.txt
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/well-known/dugganusa-com-epstein-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dugganusa-com-epstein-security.txt
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/well-known/dugganusa-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dugganusa-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/well-known/dugganusa-com-analytics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dugganusa-com-analytics-security.txt
- group: agent
  href: https://artifacts.apis.io/dugganusa-com/well-known/dugganusa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dugganusa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dugganusa-com/hosts/dugganusa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dugganusa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dugganusa-com/vendors/dugganusa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dugganusa-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://analytics.dugganusa.com/stix/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dugganusa.com/post/privacy-first-security-what-tim-cook-would-build-if-he-started-a-security-company
- group: commercial
  title: ''
  type: Pricing
  url: https://analytics.dugganusa.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pduggusa
- group: company
  title: ''
  type: Blog
  url: https://www.dugganusa.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dugganusa.com/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dugganusa.com/
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/security/dugganusa-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dugganusa-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dugganusa-com/security/dugganusa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dugganusa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dugganusa.com/
coverage:
  checked: '2026-10-30'
  detail: Cloudflare bot challenge blocks access to the security docs, preventing retrieval of a machine-readable spec.
  evidence:
  - status: 403
    url: https://security.dugganusa.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Duggan USA is listed as a stub company in the API Evangelist harvest backlog. No public website or documentation could be retrieved despite attempts using standard and rendered fetch methods, indicating the company may not have an active online presence or may restrict access. Further investigation is required to confirm its identity and any available API offerings.
image: https://static.wixstatic.com/media/fd5e2b_253df397e0a04da3b551842db6fbb2fc%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/fd5e2b_253df397e0a04da3b551842db6fbb2fc%7Emv2.jpg
layout: provider
modified: '2026-10-30'
name: dugganusa-com
nav: Providers
network: true
overview: 'dugganusa-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Services, and USA.


  dugganusa-com''s developer surface includes signup flow, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 18.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dugganusa-com/dugganusa-com-2026-11-03T131117.png
security:
- kind: domain-security
  name: dugganusa-com Domain Security
  slug: dugganusa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: dugganusa-com Vulnerability Disclosure
  slug: dugganusa-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dugganusa-com
tags:
- Company
- Technology
- Services
- USA
website: https://dugganusa.com/
---
