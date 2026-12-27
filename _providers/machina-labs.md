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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/machina-labs/security/machina-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machina-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://machinalabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.machinalabs.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.machinalabs.ai/cad-guidelines
- group: operate
  title: ''
  type: Support
  url: https://machinalabs.ai/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Machina-Labs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://machinalabs.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://machinalabs.ai/supplier-terms
- group: auth
  title: ''
  type: Compliance
  url: https://machinalabs.ai/quality
- group: company
  title: ''
  type: Blog
  url: https://machinalabs.ai/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://machinalabs.ai/resources/rss.xml
- group: agent
  href: https://artifacts.apis.io/machina-labs/llms/machina-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/machina-labs-llms.txt
- group: design
  href: https://artifacts.apis.io/machina-labs/conformance/machina-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/machina-labs-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/machina-labs/plans/machina-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/machina-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/machina-labs/rate-limits/machina-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/machina-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/machina-labs/terms/machina-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/machina-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/machina-labs/privacy/machina-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/machina-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/machina-labs/compliance/machina-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/machina-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/machina-labs/eligibility/machina-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/machina-labs-eligibility.yml
coverage:
  checked: '2026-08-25'
  detail: Machina Labs sells roboformed metal parts, not software access — its only public documentation site (docs.machinalabs.ai, a Nextra build) is a two-page CAD and Roboforming guide for manufacturing customers, and every contract-discovery path on both machinalabs.ai and docs.machinalabs.ai returned a real 404.
  evidence:
  - status: 200
    url: https://docs.machinalabs.ai/
  - status: 404
    url: https://machinalabs.ai/openapi.json
  - status: 404
    url: https://docs.machinalabs.ai/openapi.json
  - status: 404
    url: https://machinalabs.ai/.well-known/agent-card.json
  - status: 404
    url: https://machinalabs.ai/pricing
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'Machina Labs is a Chatsworth, California manufacturer that builds software-defined factories for metal structures. Its RoboCraftsman platform pairs 7-axis robots with closed-loop AI control to roboform, scan, trim, drill and finish large sheet-metal parts — up to 12 ft long and 1/4 in thick, in aluminum, steel, stainless, titanium, nickel superalloys and refractory alloys — without any custom tooling, and captures high-resolution process data as a digital twin of every part. The company serves aerospace, defense (through its Machina Bellator subsidiary), hypersonics and automotive customers, is ITAR registered and CMMC Level 2 certified, and publishes customer-facing CAD and Roboforming documentation at docs.machinalabs.ai. It does not operate a public developer program: no API reference, OpenAPI specification, SDK or developer portal is published, and integration into customer PLM/MES systems is described only as a capability sold through its sales and applications engineering
  teams.'
image: https://machinalabs.ai/hubfs/Machina-Labs_Brandmark-Logo.png
layout: provider
modified: '2026-08-25'
name: Machina Labs
nav: Providers
network: true
overview: 'Machina Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Robotics, Artificial Intelligence, and Aerospace.


  Machina Labs'' developer surface includes documentation, getting-started guide, support, engineering blog, and 15 more developer resources.'
plans:
- name: Machina Labs Plans Pricing
  plan_count: 0
  slug: machina-labs-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Machina Labs Rate Limits
  slug: machina-labs-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 20.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.24
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 21.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/machina-labs/machina-labs-2026-09-02T150428.png
security:
- kind: domain-security
  name: Machina Labs Domain Security
  slug: machina-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: machina-labs
tags:
- Company
- Manufacturing
- Robotics
- Artificial Intelligence
- Aerospace
- Defense
- Industrial Automation
- Metal Forming
- Advanced Manufacturing
website: https://machinalabs.ai/
---
