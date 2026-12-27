---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/dazn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/dazn/hosts/dazn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dazn-hosts.yml
- group: build
  href: https://artifacts.apis.io/dazn/integrations/dazn-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dazn-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dazn/vendors/dazn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dazn-vendors.yml
- group: build
  href: https://artifacts.apis.io/dazn/packages/dazn-packages.yml
  title: ''
  type: SDKs
  url: packages/dazn-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.dazn.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getndazn
- group: company
  title: ''
  type: Blog
  url: https://medium.com/dazn-tech
- group: operate
  title: ''
  type: Support
  url: https://help.dazn.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.dazn.com/hc/en-gb/articles/16391473315101-TERMS-AND-CONDITIONS-07-November-2025
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.dazn.com/hc/en-us/articles/16394152093597-Privacy-Policy-and-Cookie-Notice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dazn.com/
- group: auth
  title: ''
  type: Security
  url: https://help.dazn.com/hc/en-us/articles/16471531900317-Global-Responsible-Disclosure-for-Security-Vulnerabilities-Policy
- group: auth
  href: https://artifacts.apis.io/dazn/well-known/dazn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dazn-security.txt
- group: agent
  href: https://artifacts.apis.io/dazn/well-known/dazn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dazn-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dazn/security/dazn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dazn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dazn/security/dazn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dazn-domain-security.yml
- group: build
  href: https://artifacts.apis.io/dazn/packages/dazn-packages.yml
  title: ''
  type: Packages
  url: packages/dazn-packages.yml
- group: design
  href: https://artifacts.apis.io/dazn/lifecycle/dazn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dazn-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dazn/conformance/dazn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dazn-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/dazn/plans/dazn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dazn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dazn/rate-limits/dazn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dazn-rate-limits.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/getndazn
coverage:
  checked: '2026-08-12'
  detail: DAZN is a consumer sports-streaming product with no developer program at all — developer.dazn.com, developers.dazn.com, docs.dazn.com and api.dazn.com have no DNS records, and the only machine- readable document served anywhere on www.dazn.com is an RFC 9116 security.txt, because every other path on that host returns an identical 95,145-byte single-page-app shell.
  evidence:
  - status: 0
    url: https://developer.dazn.com/
  - status: 0
    url: https://api.dazn.com/
  - status: 200
    url: https://www.dazn.com/openapi.json
  - status: 404
    url: https://www.dazn.com/.well-known/agent-card.json
  - status: 200
    url: https://www.dazn.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'DAZN is a global over-the-top live sports streaming service headquartered in London and owned by Access Industries. Launched in 2015 out of the former Perform Group, it streams boxing, football, MotoGP, UFC and other rights to subscribers across more than 200 countries and territories, and has expanded through the acquisitions of Eleven Group, Foxtel/Kayo Sports and ViewLift, alongside the DAZN Bet and DAZN Media brands. DAZN operates a large Node.js microservice estate on AWS and publishes open source engineering tooling (the Kopytko Roku ecosystem, dazn-lambda-powertools) from its GitHub organization, but it runs no public developer program: there is no developer portal, no API reference, and no machine-readable specification for the consumer platform APIs that power its apps.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-12'
name: DAZN
nav: Providers
network: true
overview: 'DAZN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Streaming, Sports, Media, Entertainment, and Video.


  DAZN''s developer surface includes engineering blog, support, and 21 more developer resources.'
plans:
- name: DAZN Plans Pricing
  plan_count: 0
  slug: dazn-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: DAZN Rate Limits
  slug: dazn-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 11.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 48.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.3
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dazn/dazn-2026-09-02T145225.png
security:
- kind: domain-security
  name: DAZN Domain Security
  slug: dazn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DAZN Vulnerability Disclosure
  slug: dazn-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dazn
tags:
- Streaming
- Sports
- Media
- Entertainment
- Video
- OTT
- Live Streaming
- Broadcasting
- Subscription
- Open Source
website: https://www.dazn.com/
---
