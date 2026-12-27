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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/infera/security/infera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infera-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/infera/security/infera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infera/security/infera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infera.bio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infera.bio/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infera.bio/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.infera.bio/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.infera.bio/security
- group: commercial
  href: https://artifacts.apis.io/infera/terms/infera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infera/privacy/infera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infera/eligibility/infera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/infera/data-license/infera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infera-data-license.yml
created: '2026-07-17'
description: Infera is an AI-native laboratory automation platform (Y Combinator, Spring 2026) that converts plain-English descriptions of experiments into validated, instrument-ready runs across the lab instruments a team already owns. It compiles protocols into vendor-specific scripts for liquid handlers, plate readers, mass spectrometers, thermocyclers and centrifuges (Opentrons, Hamilton, Tecan and others), limits AI to initial drafts while keeping downstream steps deterministic and fully checkable, supports both automated and manual bench procedures, and maintains an end-to-end audit trail of protocols and runs. Founded in San Francisco by Troy Zhang and Chloe Sow.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/infera.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.infera.bio over HTTP.
  name: Infera MCP Server
  slug: infera
modified: '2026-07-19'
name: Infera
nav: Providers
network: true
overview: Infera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laboratory Automation, Biotechnology, Life Sciences, and Artificial Intelligence.
random_paper: 29
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    base: 14.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 9.5
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infera/infera-2026-07-25T222354.png
security:
- kind: domain-security
  name: Infera Domain Security
  slug: infera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Infera Vulnerability Disclosure
  slug: infera-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Infera Trust Center
  slug: infera-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: infera
tags:
- Company
- Laboratory Automation
- Biotechnology
- Life Sciences
- Artificial Intelligence
- Protocol
- Software-as-a-Service
- Automation
website: https://www.infera.bio
---
