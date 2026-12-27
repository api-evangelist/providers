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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the Noom website at www.noom.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: Noom Website (WordPress REST)
  slug: noom-com-website-wordpress-rest
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.noom.com/
- group: company
  title: ''
  type: Blog
  url: https://www.noom.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.noom.com/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.noom.com/support/
- group: start
  title: ''
  type: Login
  url: https://account.noom.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.noom.com/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.noom.com/terms-and-conditions-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.noom.com/noom-privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/noom
- group: auth
  title: ''
  type: Compliance
  url: https://trust.noom.com/
- group: auth
  href: https://artifacts.apis.io/noom/security/noom-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/noom-trust-center.yml
- group: design
  href: https://artifacts.apis.io/noom/conformance/noom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noom-conformance.yml
- group: auth
  href: https://artifacts.apis.io/noom/security/noom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/noom/llms/noom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noom-llms.txt
- group: other
  title: ''
  type: Profile
  url: https://forgeglobal.com/noom_stock/
- group: commercial
  href: https://artifacts.apis.io/noom/terms/noom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noom/privacy/noom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noom/compliance/noom-compliance.yml
  title: ''
  type: Attestations
  url: compliance/noom-compliance.yml
- group: other
  href: https://artifacts.apis.io/noom/eligibility/noom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/noom/data-license/noom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noom-data-license.yml
created: '2026-07-31'
description: Noom, Inc. is a New York-based digital health company founded in 2008 by Saeju Jeong and Artem Petakov, best known for a psychology-based weight-management mobile app that pairs behaviour-change coursework and human coaching with food logging, activity tracking and, through Noom Med, clinician-prescribed GLP-1 medication. Alongside the direct-to-consumer subscription, Noom sells to employers, health plans and health systems through Noom Healthy Weight, Noom Diabetes Prevention, the Noom GLP-1 Companion and a Noom Med Center of Excellence. Noom publishes no public developer portal, no OpenAPI/GraphQL contract and no client SDKs; its application host api.noom.com answers every anonymous request with HTTP 401 UNAUTHENTICATED, and health-system integration is described only as a business capability ("we can integrate into major EHR platforms") with no published specification. The only anonymously callable machine-readable surface found is the WordPress/Altis REST API behind the
  noom.com marketing and blog site.
image: https://www.noom.com/tachyon/2022/11/noom-logo-social-t.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.noom.com over HTTP.
  name: Noom MCP Server
  slug: noom
modified: '2026-07-31'
name: Noom
nav: Providers
network: true
overview: 'Noom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Weight Management, and Wellness.


  Noom''s developer surface includes engineering blog, support, pricing, and 17 more developer resources.'
random_paper: 1
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 25.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.5
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noom/noom-2026-08-07T185500.png
security:
- kind: domain-security
  name: Noom Domain Security
  slug: noom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Noom Trust Center
  slug: noom-trust-center
  summary_line: trust center published
slug: noom
tags:
- Company
- Health
- Digital Health
- Weight Management
- Wellness
- Behavioral Health
- Telehealth
- Nutrition
- Consumer Health
- Mobile App
website: https://www.noom.com/
---
