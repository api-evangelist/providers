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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.dialoguslabs.com/
- group: auth
  title: ''
  type: Security
  url: https://www.dialoguslabs.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.dialoguslabs.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dialoguslabs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dialoguslabs.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.dialoguslabs.com/help
- group: design
  href: https://artifacts.apis.io/dialogus/conformance/dialogus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialogus-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dialogus/security/dialogus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialogus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dialogus/terms/dialogus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dialogus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dialogus/privacy/dialogus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dialogus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dialogus/compliance/dialogus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dialogus-compliance.yml
- group: other
  href: https://artifacts.apis.io/dialogus/eligibility/dialogus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dialogus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dialogus/data-license/dialogus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dialogus-data-license.yml
created: '2026-07-17'
description: Dialogus is a frontier AI voice lab building infrastructure for enterprise-grade voice agents that resolve, trace, and control every live conversation across phone systems, internal workflows, and customer systems. Its platform connects voice agents to phone systems, internal tools, databases, CRMs, and messaging channels, with human escalation flows, monitoring, and compliance built in. Agents run a Listen, Reason, Act, and Report loop that detects turns, silence, and intent, constrains the model with workflow state and policies, executes approved tools, and produces auditable transcripts and outcomes. Dialogus targets live customer support, phone order-taking into the POS, and past-due collections, and positions itself as SOC 2 compliant for live operations. Founded by ex-Google, Meta, and Microsoft engineers, it is a Y Combinator Summer 2026 company based in San Francisco.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dialogus.png
layout: provider
modified: '2026-07-18'
name: Dialogus
nav: Providers
network: true
overview: 'Dialogus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice Agents, AI Agents, Conversational AI, and Customer Service.


  Dialogus'' developer surface includes support and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 17.9
      score: 22.2
      weight: 0.15
    base: 17.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dialogus/dialogus-2026-07-25T211911.png
security:
- kind: domain-security
  name: Dialogus Domain Security
  slug: dialogus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dialogus
tags:
- Company
- Voice Agents
- AI Agents
- Conversational AI
- Customer Service
- Contact Center
- Collection
- Compliance
website: https://www.dialoguslabs.com/
---
