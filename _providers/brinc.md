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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://brincdrones.com
- group: company
  title: ''
  type: Blog
  url: https://brincdrones.com/all-news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brincdrones.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/brinc/well-known/brinc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brinc-security.txt
- group: agent
  href: https://artifacts.apis.io/brinc/well-known/brinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brinc-well-known.yml
- group: auth
  href: https://artifacts.apis.io/brinc/well-known/brinc-security.txt
  title: ''
  type: Security
  url: well-known/brinc-security.txt
- group: auth
  href: https://artifacts.apis.io/brinc/security/brinc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brinc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brinc/security/brinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brinc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/brinc/llms/brinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brinc-llms.txt
- group: other
  href: https://artifacts.apis.io/brinc/privacy/brinc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brinc-privacy-policy.yml
created: '2026-07-17'
description: BRINC builds a connected ecosystem of drones, software, and services purpose-built for public safety in the United States. Its Drone as First Responder (DFR) systems — the Guardian and Responder outdoor drones, the Lemur 2 indoor tactical drone, and the throwable BRINC Ball — pair with LiveOps teleoperations software (livestreaming, two-way comms, evidence management) to put a camera overhead within seconds of a 911 call. BRINC reports deployments across 900+ public safety agencies in all 50 states, sub-70-second average drone arrival times, and a recent $125M funding round. The company also runs its Safeguard upgrade-and-repair program and grant/DFR playbook services. BRINC exposes no public developer API, SDK, or MCP surface as of this profile; this entry is enriched from the company's public web presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brinc.png
layout: provider
modified: '2026-07-18'
name: BRINC
nav: Providers
network: true
overview: 'BRINC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Public Safety, Law Enforcement, and Emergency Response.


  BRINC''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brinc/brinc-2026-08-07T162846.png
security:
- kind: domain-security
  name: BRINC Domain Security
  slug: brinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BRINC Vulnerability Disclosure
  slug: brinc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: brinc
tags:
- Company
- Drones
- Public Safety
- Law Enforcement
- Emergency Response
- Drone as First Responder
- Hardware
- Software
website: https://brincdrones.com
---
