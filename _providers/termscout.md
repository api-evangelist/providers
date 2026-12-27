---
access_model:
  confidence: high
  label: Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - https://www.termscout.com/termscout-pricing
  - https://api.termscout.com/docs
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.termscout.com
  baseurl_source: declared
  description: The Contract Positions API from TermScout — 1 operation(s) for contract positions.
  name: TermScout Contract Positions API
  slug: termscout-contract-positions-api
- baseURL: https://api.termscout.com
  baseurl_source: declared
  description: The Contracts API from TermScout — 9 operation(s) for contracts.
  name: TermScout Contracts API
  slug: termscout-contracts-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/termscout/rate-limits/termscout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/termscout-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.termscout.com/rss.xml
- group: other
  href: https://artifacts.apis.io/termscout/capabilities/termscout-capability-edges.yml
  title: TermScout Business Capability Map
  type: CapabilityMap
  url: capabilities/termscout-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/termscout/overlays/termscout-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/termscout-data-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/termscout/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://termscout.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.termscout.com
- group: operate
  title: ''
  type: Support
  url: https://learn.termscout.com/knowledge
- group: commercial
  title: ''
  type: Pricing
  url: https://www.termscout.com/termscout-pricing
- group: start
  title: ''
  type: Login
  url: https://app.termscout.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.termscout.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.termscout.com/privacy
- group: auth
  href: https://artifacts.apis.io/termscout/security/termscout-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/termscout-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.termscout.com/
- group: auth
  title: ''
  type: Security
  url: https://security.termscout.com/
- group: auth
  href: https://artifacts.apis.io/termscout/security/termscout-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/termscout-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/termscout/security/termscout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/termscout-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/termscout/llms/termscout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/termscout-llms.txt
- group: commercial
  href: https://artifacts.apis.io/termscout/plans/termscout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/termscout-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/termscout/terms/termscout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/termscout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/termscout/eligibility/termscout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/termscout-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/termscout/data-license/termscout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/termscout-data-license.yml
created: '2026-07-17'
description: 'TermScout is a contract intelligence and certification company for legal, procurement, and sales teams. Its platform analyzes and benchmarks commercial agreements against market standards, generates contract signals through Certify (AI contract analysis), and certifies contracts with TrustMark as an external, third-party signal of fairness that helps buyers and sellers close deals faster with less negotiation. TermScout was surfaced as a Techstars portfolio company and profiled in the API Evangelist network. TermScout does publish a machine-readable contract: an OpenAPI 3.0.1 definition for the "termscout-data" API is served anonymously at https://api.termscout.com/docs, covering contract upload, processing status, extracted fields, citations, predicted labels and red flags, playbook results, and aggregate market data across contract positions. The API itself is key-gated (x-api-key plus an Authorization bearer credential) and access is arranged through sales; there is no self-serve
  developer portal, SDK, or published API reference. Its end-user products are delivered through the app.termscout.com web application, which also publishes an llms.txt index of public TrustMark contract reports.'
finops:
- has_sources: true
  method: derived
  name: TermScout Finops
  primary_unit: certified agreement
  service_category: ''
  slug: termscout-finops
  template: false
image: https://www.termscout.com/hs-fs/hubfs/Vector%20(21).png
layout: provider
modified: '2026-10-06'
name: TermScout
nav: Providers
network: true
overview: 'TermScout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Contract Positions API and Contracts API. Tagged areas include Company, Legal Tech, Contract Intelligence, Contract Certification, and Contract Analysis.


  The TermScout catalog on APIs.io includes 1 Spectral governance ruleset.


  TermScout''s developer surface includes engineering blog, support, pricing, and 19 more developer resources.'
plans:
- name: TermScout Plans Pricing
  plan_count: 7
  slug: termscout-plans-pricing
- name: TermScout Price Estimates
  plan_count: 0
  slug: termscout-price-estimates
random_paper: 38
rate_limits:
- limit_count: 0
  name: TermScout Rate Limits
  slug: termscout-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: TermScout API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 1
  slug: termscout-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.1
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 50.3
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 47.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/termscout/termscout-2026-08-17T082319.png
security:
- kind: authentication
  name: TermScout Authentication
  slug: termscout-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: TermScout Domain Security
  slug: termscout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TermScout Vulnerability Disclosure
  slug: termscout-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: TermScout Trust Center
  slug: termscout-trust-center
  summary_line: SOC 2, GDPR, CCPA
skill_count: 3
skills:
- name: Analyze a contract end to end
  slug: termscout-analyze-a-contract
  url: https://artifacts.apis.io/termscout/skills/termscout-analyze-a-contract.md
- name: Benchmark a contract term against market data
  slug: termscout-benchmark-against-market
  url: https://artifacts.apis.io/termscout/skills/termscout-benchmark-against-market.md
- name: Review red flags and playbook results
  slug: termscout-review-red-flags-and-playbook
  url: https://artifacts.apis.io/termscout/skills/termscout-review-red-flags-and-playbook.md
slug: termscout
tags:
- Company
- Legal Tech
- Contract Intelligence
- Contract Certification
- Contract Analysis
- Procurement
- Legal Operations
- Sales Enablement
- Artificial Intelligence
- Contract Data
- Document Analysis
website: https://termscout.com/
---
