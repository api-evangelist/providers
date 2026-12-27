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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.paxerahealth.com/
- group: agent
  href: https://artifacts.apis.io/paxerahealth/well-known/paxerahealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paxerahealth-well-known.yml
- group: other
  href: https://artifacts.apis.io/paxerahealth/hosts/paxerahealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paxerahealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/paxerahealth/vendors/paxerahealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paxerahealth-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://paxerahealth.com/register/thanks/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paxerahealth.com/privacypolicy/
- group: company
  title: ''
  type: Newsroom
  url: https://paxerahealth.com/about/media/
- group: other
  title: ''
  type: Leadership
  url: https://paxerahealth.com/about/leadership/
- group: company
  title: ''
  type: Blog
  url: https://paxerahealth.com/blog/
- group: auth
  href: https://artifacts.apis.io/paxerahealth/security/paxerahealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paxerahealth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paxerahealth/security/paxerahealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paxerahealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paxerahealth.com/
coverage:
  checked: '2026-12-18'
  detail: No public API documentation or contract found; attempts to locate OpenAPI or developer portal were blocked by authentication requirements.
  evidence:
  - status: 200
    url: https://paxerahealth.com
  reason: auth-required
  state: gated
created: '2026-12-18'
description: PaxeraHealth provides an AI-driven medical imaging platform offering solutions such as PaxeraUltimaAI, ARK no‑code algorithm builder, vendor‑neutral archive, PACS and Vibe Imaging. The company serves radiologists, clinicians and healthcare providers worldwide, delivering integrated imaging workflows, AI model development, and data management to improve diagnostic efficiency and patient care. PaxeraHealth also offers consulting, support services, and compliance with standards like ISO 27001, ISO 13485, and HIPAA.
image: https://paxerahealth.com/wp-content/uploads/2018/01/PaxeraHealth.jpg
layout: provider
modified: '2026-12-18'
name: PaxeraHealth
nav: Providers
network: true
overview: 'PaxeraHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Imaging, AI Platform, Enterprise Imaging, Vendor Neutral Archive, and Picture Archiving and Communication System.


  PaxeraHealth''s developer surface includes signup flow, engineering blog, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 12.1
      score: 13.9
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PaxeraHealth Domain Security
  slug: paxerahealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PaxeraHealth Trust Center
  slug: paxerahealth-trust-center
  summary_line: ISO 27001, HIPAA
slug: paxerahealth
tags:
- Medical Imaging
- AI Platform
- Enterprise Imaging
- Vendor Neutral Archive
- Picture Archiving and Communication System
- Healthcare IT
website: https://paxerahealth.com/
---
