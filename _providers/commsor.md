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
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/commsor/plans/commsor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commsor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/commsor/rate-limits/commsor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commsor-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/commsor/security/commsor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commsor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.commsor.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/commsor_stock/
- group: start
  title: ''
  type: SignUp
  url: https://www.commsor.com/get-started
- group: start
  title: ''
  type: Login
  url: https://dashboard.commsor.com/signin
- group: operate
  title: ''
  type: Support
  url: https://support.commsor.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.commsor.com/
- group: company
  title: ''
  type: Blog
  url: https://www.commsor.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.commsor.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commsor.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/commsor
- group: operate
  title: ''
  type: StatusPage
  url: https://status.commsor.com/
- group: auth
  title: ''
  type: Security
  url: https://www.commsor.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.commsor.com/security
- group: agent
  href: https://artifacts.apis.io/commsor/llms/commsor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commsor-llms.txt
- group: design
  href: https://artifacts.apis.io/commsor/lifecycle/commsor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commsor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commsor/conformance/commsor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commsor-conformance.yml
- group: auth
  href: https://artifacts.apis.io/commsor/security/commsor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commsor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/commsor/security/commsor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/commsor-trust-center.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commsor
- group: build
  href: https://artifacts.apis.io/commsor/packages/commsor-packages.yml
  title: ''
  type: Packages
  url: packages/commsor-packages.yml
- group: commercial
  href: https://artifacts.apis.io/commsor/terms/commsor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commsor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commsor/privacy/commsor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commsor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commsor/compliance/commsor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/commsor-compliance.yml
- group: other
  href: https://artifacts.apis.io/commsor/eligibility/commsor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commsor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/commsor/data-license/commsor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commsor-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Commsor ships no developer program for its Go-to-Network product — the nav "Pricing" link 404s, the nav "Help Center" link 302s off-domain to docs.platform.clearslide.com, and the only public API reference anywhere under this company is a GitHub wiki page (the Titanoboa workflow engine's REST API, in Commsor's own org) that publishes no OpenAPI, Postman collection or schema.
  evidence:
  - status: 200
    url: https://github.com/commsor/titanoboa/wiki/API-Documentation
  - status: 200
    url: https://dashboard.commsor.com/openapi.json
  - status: 404
    url: https://www.commsor.com/pricing
  - status: 302
    url: https://help.commsor.com/en/
  - status: 404
    url: https://www.commsor.com/.well-known/agent-card.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-04'
description: Commsor is a go-to-network (GTN) platform for B2B revenue teams. It maps the collective relationship graph of a company's employees, executives, investors, advisors, customers and community, then surfaces the warmest path into a target account so sellers and marketers can source pipeline through trusted introductions and referrals instead of cold outbound. The platform ingests relationship and engagement data from connected systems (HubSpot CRM, uploaded lists, and other connectors), scores network signals against company events, and routes intro requests to the person best placed to make them. Commsor previously operated a community-operations analytics platform and publishes a knowledge base, a Go-to-Network methodology curriculum (GTN University), guides and a blog. It does not currently publish a public developer portal, OpenAPI definition, or self-serve API documentation; a legacy REST API was enabled per-account on request during the community-platform era, and a Zapier
  app remains the documented programmatic write path. On 2026-07-23 The Swarm announced it is acquiring Commsor and winding down the Commsor products, folding selected features into The Swarm; no product sunset date has been published and the application and status page remain live.
image: https://cdn.prod.website-files.com/66d99f67e13dcd48af21215f/66fa7f64855ba4e9e0494fed_favicon_256x256.png
layout: provider
modified: '2026-08-13'
name: Commsor
nav: Providers
network: true
overview: 'Commsor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Marketing, Go To Network, and Referrals.


  Commsor''s developer surface includes signup flow, support, engineering blog, and 25 more developer resources.'
plans:
- name: Commsor Plans Pricing
  plan_count: 0
  slug: commsor-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Commsor Rate Limits
  slug: commsor-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 23.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 25.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commsor/commsor-2026-08-07T163708.png
security:
- kind: domain-security
  name: Commsor Domain Security
  slug: commsor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Commsor Vulnerability Disclosure
  slug: commsor-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Commsor Trust Center
  slug: commsor-trust-center
  summary_line: SOC 2, GDPR
slug: commsor
tags:
- Company
- Sales
- Marketing
- Go To Network
- Referrals
- Relationship Intelligence
- Revenue Operations
- Community
- B2B
website: https://www.commsor.com/
---
