---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TenderLead Agentic Access
  operation_count: 7
  slug: tenderlead-co-uk-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://tenderlead.co.uk
  baseurl_source: declared
  description: The Access Request API from TenderLead, for access request.
  name: TenderLead Access Request API
  slug: tenderlead-co-uk-access-request-api
- baseURL: https://tenderlead.co.uk
  baseurl_source: declared
  description: The Auth API from TenderLead, for auth.
  name: TenderLead Auth API
  slug: tenderlead-co-uk-auth-api
- baseURL: https://tenderlead.co.uk
  baseurl_source: declared
  description: The Briefs API from TenderLead, for briefs.
  name: TenderLead Briefs API
  slug: tenderlead-co-uk-briefs-api
- baseURL: https://tenderlead.co.uk
  baseurl_source: declared
  description: The Feedback API from TenderLead, for feedback.
  name: TenderLead Feedback API
  slug: tenderlead-co-uk-feedback-api
- baseURL: https://tenderlead.co.uk
  baseurl_source: declared
  description: The Unsubscribe API from TenderLead, for unsubscribe.
  name: TenderLead Unsubscribe API
  slug: tenderlead-co-uk-unsubscribe-api
- baseURL: https://tenderlead.co.uk
  baseurl_source: declared
  description: The Waitlist API from TenderLead, for waitlist.
  name: TenderLead Waitlist API
  slug: tenderlead-co-uk-waitlist-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/tenderlead-co-uk/capabilities/tenderlead-co-uk-capability-edges.yml
  title: TenderLead Business Capability Map
  type: CapabilityMap
  url: capabilities/tenderlead-co-uk-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tenderlead-co-uk/plans/tenderlead-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tenderlead-co-uk-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/tenderlead-co-uk/cli/tenderlead-co-uk-cli.yml
  title: ''
  type: CLI
  url: cli/tenderlead-co-uk-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://tenderlead.co.uk/privacy
- group: agent
  href: https://artifacts.apis.io/tenderlead-co-uk/llms/tenderlead-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenderlead-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/tenderlead-co-uk/well-known/tenderlead-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tenderlead-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/tenderlead-co-uk/well-known/tenderlead-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tenderlead-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/tenderlead-co-uk/hosts/tenderlead-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenderlead-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenderlead-co-uk/vendors/tenderlead-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tenderlead-co-uk-vendors.yml
- group: build
  href: https://artifacts.apis.io/tenderlead-co-uk/packages/tenderlead-co-uk-packages.yml
  title: ''
  type: SDKs
  url: packages/tenderlead-co-uk-packages.yml
- group: build
  href: https://artifacts.apis.io/tenderlead-co-uk/packages/tenderlead-co-uk-packages.yml
  title: ''
  type: Packages
  url: packages/tenderlead-co-uk-packages.yml
- group: start
  title: ''
  type: Login
  url: https://tenderlead.co.uk/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://tenderlead.co.uk/llms.txt
- group: auth
  href: https://artifacts.apis.io/tenderlead-co-uk/security/tenderlead-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tenderlead-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tenderlead-co-uk/security/tenderlead-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenderlead-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenderlead.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://tenderlead.co.uk/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tenderlead.co.uk/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenderlead.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenderlead.co.uk/privacy
created: '2026-11-26'
description: TenderLead provides UK tender intelligence software that helps suppliers, consultants, and contractors find, qualify, track, and respond to public‑sector tenders. The platform offers source‑linked summaries, fit scoring, compliance checks, deadline tracking, and workflow support, with team‑level access for collaborative bid preparation.
image: https://tenderlead.co.uk/tenderlead-social-card.png
json_schemas:
- name: DailyBrief
  property_count: 3
  slug: tenderlead-co-uk-daily-brief
jsonld:
- class_count: 2
  name: Tenderlead Co Uk Context
  property_count: 6
  slug: tenderlead-co-uk-context
layout: provider
modified: '2026-11-26'
name: TenderLead
nav: Providers
network: true
overview: 'TenderLead publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Access Request API, Auth API, Briefs API, and 3 more. Tagged areas include Company, Tender, Procurement, United Kingdom, and Software-as-a-Service.


  The TenderLead catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TenderLead''s developer surface includes CLI, API reference, documentation, pricing, and 16 more developer resources.'
plans:
- name: TenderLead Plans Pricing
  plan_count: 2
  slug: tenderlead-co-uk-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: TenderLead API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: tenderlead-co-uk-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.28
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 53.5
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TenderLead Authentication
  slug: tenderlead-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TenderLead Domain Security
  slug: tenderlead-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TenderLead Vulnerability Disclosure
  slug: tenderlead-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: tenderlead-co-uk-request-access
  slug: tenderlead-co-uk-request-access
  url: https://artifacts.apis.io/tenderlead-co-uk/skills/tenderlead-co-uk-request-access.md
slug: tenderlead-co-uk
tags:
- Company
- Tender
- Procurement
- United Kingdom
- Software-as-a-Service
website: https://tenderlead.co.uk/
---
