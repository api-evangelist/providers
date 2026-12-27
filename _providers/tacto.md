---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://tacto.ai/en
- group: company
  title: ''
  type: Blog
  url: https://tacto.ai/en/blog
- group: operate
  title: ''
  type: Support
  url: https://tacto.ai/en/community
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tacto.ai/en/data-privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tacto-ai
- group: auth
  title: ''
  type: Security
  url: https://tacto.ai/en/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tacto.ai
- group: auth
  title: ''
  type: Compliance
  url: https://tacto.ai/en/security
- group: design
  href: https://artifacts.apis.io/tacto/conformance/tacto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tacto-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tacto/security/tacto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tacto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tacto/security/tacto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tacto-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tacto/privacy/tacto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tacto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tacto/compliance/tacto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tacto-compliance.yml
created: '2026-07-17'
description: 'Tacto (Tacto Technology GmbH) is a Munich-based AI procurement intelligence platform for manufacturing companies. It unifies internal ERP and engineering data with external market intelligence to power AI agents that automate procurement work across four areas: Supplier Intelligence (centralized supplier management with documents, evaluations and performance data), Spend & Cost Intelligence (spend analysis and savings identification), Sourcing Intelligence (AI-optimized RFQ and price inquiries) and Compliance Intelligence (automated regulatory and supply-chain due-diligence detection). Tacto is ISO/IEC 27001:2022 certified and GDPR compliant with EU-only hosting and an audit log of every AI action. It does not publish a public API or developer program; this profile captures the company''s corporate, security and compliance surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tacto.png
layout: provider
modified: '2026-07-21'
name: Tacto
nav: Providers
network: true
overview: 'Tacto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Procurement, Supply Chain, and Manufacturing.


  Tacto''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 15.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 17.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tacto/tacto-2026-10-11T130555.png
security:
- kind: domain-security
  name: Tacto Domain Security
  slug: tacto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tacto Vulnerability Disclosure
  slug: tacto-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tacto Trust Center
  slug: tacto-trust-center
  summary_line: ISO/IEC 27001:2022, GDPR
slug: tacto
tags:
- Company
- Business Applications
- Procurement
- Supply Chain
- Manufacturing
- Artificial Intelligence
- Sourcing
- Compliance
- Germany
website: https://tacto.ai/en
---
