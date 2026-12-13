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
    agentic_access: derived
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
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: alphin Agentic Access
  operation_count: 1
  slug: alphin-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Backend API for alphin App
  name: alphin API
  slug: alphin-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/alphin/vocabulary/alphin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alphin-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alphin/agentic-access/alphin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alphin-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/alphin/rules/alphin-rules.yml
  title: ''
  type: Spectral
  url: rules/alphin-rules.yml
- group: design
  href: https://artifacts.apis.io/alphin/conformance/alphin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alphin-conformance.yml
- group: other
  href: https://artifacts.apis.io/alphin/hosts/alphin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alphin-hosts.yml
- group: other
  href: https://artifacts.apis.io/alphin/vendors/alphin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alphin-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alphin/security/alphin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/alphin/plans/alphin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alphin-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.alphin.com/
- group: company
  title: ''
  type: Blog
  url: https://www.alphin.com/en/blog-en
- group: start
  title: ''
  type: Login
  url: https://app.alphin.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alphin.com/en/gtc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alphin.com/en/utility-pages/data-protection
- group: commercial
  href: https://artifacts.apis.io/alphin/terms/alphin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alphin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alphin/privacy/alphin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alphin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alphin/eligibility/alphin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alphin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alphin/data-license/alphin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alphin-data-license.yml
created: '2026-07-17'
description: alphin is a Berlin-based marketing platform for local small businesses, giving restaurants, cafes, salons, and similar SMBs an all-in-one app to manage and automate their online presence. Its product suite spans review collection (alphin Reviews), Instagram and social management (alphin Socials), professional photography (alphin Photos), local influencer marketing (alphin Local Influencers), targeted Instagram advertising (alphin Local Ads), and multi-platform profile management across Google, TripAdvisor, and Yelp (alphin Portals), consolidated into one dashboard with daily reporting and analytics. Founded in 2016 (as Freachly GmbH), alphin serves 1,000+ local businesses across Germany, Austria, the UK, and Israel, and is backed by HV Capital, Partech, Scale Capital, and Wille Finance. alphin publishes no public API, developer portal, or SDKs; the product is delivered through its web and mobile Business App.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alphin.png
layout: provider
modified: '2026-08-12'
name: alphin
nav: Providers
network: true
overview: 'alphin publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Local Marketing, Small Business, and Social Media.


  The alphin catalog on APIs.io includes 1 Spectral governance ruleset.


  alphin''s developer surface includes engineering blog and 16 more developer resources.'
plans:
- name: alphin Plans Pricing
  plan_count: 0
  slug: alphin-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: alphin API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: alphin-rules
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 18.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 24
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.1
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/alphin/alphin-2026-07-25T195801.png
security:
- kind: domain-security
  name: alphin Domain Security
  slug: alphin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alphin
tags:
- Company
- Marketing
- Local Marketing
- Small Business
- Social Media
- Reviews
- Advertising
- Software-as-a-Service
website: https://www.alphin.com/
---
