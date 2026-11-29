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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.fiverr.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.fiverr.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.fiverr.com/resources/guides
- group: start
  title: ''
  type: SignUp
  url: https://www.fiverr.com/join
- group: start
  title: ''
  type: Login
  url: https://www.fiverr.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fiverr.com/legal-portal/legal-terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fiverr.com/legal-portal/privacy/privacy-policy
- group: agent
  href: https://artifacts.apis.io/fiverr/well-known/fiverr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fiverr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fiverr/well-known/fiverr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fiverr-security.txt
- group: auth
  href: https://artifacts.apis.io/fiverr/security/fiverr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiverr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fiverr/security/fiverr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fiverr-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fiverr.com/.well-known/security.txt
created: '2026-07-17'
description: 'Fiverr is a global online marketplace for freelance digital services, founded in 2010 and headquartered in Tel Aviv, Israel, and publicly traded on the New York Stock Exchange (NYSE: FVRR). The platform connects businesses and individuals with freelancers offering "gigs" across hundreds of categories including graphic design, writing and translation, programming and tech, video and animation, digital marketing, music and audio, and AI services. Fiverr also operates Fiverr Pro and Fiverr Enterprise for vetted talent and managed teams, Fiverr Workspace for freelancer business tooling, and an affiliate partnership program. Fiverr does not currently publish a public developer API portal or OpenAPI-described API; its programmatic surfaces are limited to the consumer marketplace and partner/affiliate integrations. This profile was surfaced as a portfolio company of Accel and Bessemer Venture Partners and enriched with the public identity, security, and discovery signals available.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fiverr.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fiverr.com over HTTP; 7 tools listed.
  name: Fiverr MCP Server
  slug: fiverr
modified: '2026-07-19'
name: Fiverr
nav: Providers
network: true
overview: 'Fiverr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Freelance, Marketplace, and Gig Economy.


  Fiverr''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 13.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 14.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fiverr/fiverr-2026-08-07T165337.png
security:
- kind: domain-security
  name: Fiverr Domain Security
  slug: fiverr-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fiverr Vulnerability Disclosure
  slug: fiverr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fiverr
tags:
- Company
- Consumer
- Freelance
- Marketplace
- Gig Economy
- Digital Services
website: https://www.fiverr.com
---
