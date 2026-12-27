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
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://levity.ai/
- group: company
  title: ''
  type: Blog
  url: https://levity.ai/en/blog
- group: start
  title: ''
  type: Login
  url: https://next.levity.ai
- group: operate
  title: ''
  type: Support
  url: https://levity.ai/en/demo
- group: operate
  title: ''
  type: FAQ
  url: https://levity.ai/en/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://levity.ai/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://levity.ai/en/legal/privacy-policy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://levity.ai/en/legal/dpa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LevityAI
- group: agent
  href: https://artifacts.apis.io/levity/llms/levity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/levity-llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.levity.ai/
- group: design
  href: https://artifacts.apis.io/levity/lifecycle/levity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/levity-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://levity.ai/en/security
- group: auth
  href: https://artifacts.apis.io/levity/security/levity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/levity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/levity/security/levity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/levity-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.levity.ai/
- group: auth
  href: https://artifacts.apis.io/levity/security/levity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levity-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/levity/terms/levity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/levity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/levity/privacy/levity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/levity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/levity/compliance/levity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/levity-compliance.yml
- group: other
  href: https://artifacts.apis.io/levity/eligibility/levity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/levity-eligibility.yml
created: '2026-07-17'
description: Levity (Levity AI GmbH, Berlin, Germany) is a Communication Intelligence platform for the global supply chain, delivering AI automation for freight operations on top of the systems logistics teams already run rather than replacing them. It turns the email and phone traffic that drives day-to-day freight work - quoting, order entry, track-and-trace, document processing and carrier communication, in any language - into structured, automated workflows with humans kept in the loop. The platform pairs inbox analytics (a control tower over millions of emails), an AI automation flow builder, human-in-the-loop review and a feedback loop that turns operator corrections into continuous model improvement. Levity integrates with named TMS platforms including CargoWise, MercuryGate, Descartes, SAP and Oracle, plus custom, in-house and legacy systems. Levity reports 100M+ emails processed and 5M+ working hours saved, serving customers such as ECU Worldwide, Gebrueder Weiss, DPD, LKW Walter
  and FitzMark across North America and DACH. Levity is backed by Balderton Capital. Levity publishes no public self-serve API, developer portal or SDKs - the product is sold and onboarded through sales - but it does publish an llms.txt, a status page, a trust center and a security program.
image: https://levityai.pages.dev/images/preview.png
layout: provider
modified: '2026-07-19'
name: Levity
nav: Providers
network: true
overview: 'Levity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Logistics, Supply Chain, and Freight.


  Levity''s developer surface includes engineering blog, support, FAQ, and 18 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 21.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 21.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/levity/levity-2026-07-25T224952.png
security:
- kind: domain-security
  name: Levity Domain Security
  slug: levity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Levity Vulnerability Disclosure
  slug: levity-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Levity Trust Center
  slug: levity-trust-center
  summary_line: ISO 27001, SOC 2 Type II
slug: levity
tags:
- Company
- Artificial Intelligence
- Logistics
- Supply Chain
- Freight
- Workflow Automation
- Email
- Document Processing
- Software-as-a-Service
website: https://levity.ai/
---
