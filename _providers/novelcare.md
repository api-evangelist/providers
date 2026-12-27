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
- group: other
  href: https://artifacts.apis.io/novelcare/hosts/novelcare-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/novelcare-hosts.yml
- group: other
  href: https://artifacts.apis.io/novelcare/vendors/novelcare-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/novelcare-vendors.yml
- group: auth
  href: https://artifacts.apis.io/novelcare/security/novelcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novelcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.novelcare.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novelcare.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.novelcare.com/terms-of-use
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.novelcare.com/trust
coverage:
  checked: '2026-12-25'
  detail: Novelcare's site presents a B2B clinical-trial patient-access platform whose EMR connections are integrator-delivered to partner practices; there is no developer portal, no documentation host, no API or SDK page, and no published machine-readable contract on any owned host.
  evidence:
  - status: 200
    url: https://www.novelcare.com
  - status: 404
    url: https://www.novelcare.com/developers
  - status: 404
    url: https://www.novelcare.com/api
  - status: 404
    url: https://www.novelcare.com/docs
  - status: 404
    url: https://www.novelcare.com/integrations
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Novelcare is a clinical trial patient access platform that connects treating physicians, research sponsors, contract research organizations, and trial sites across the United States. The company integrates with provider EMRs to match patients to eligible studies, drafts referrals for physician approval, and operates under a HIPAA, Anti-Kickback Statute, and IRB-compliant foundation. The Novelcare Network supports studies across cardiovascular, metabolic, renal, hepatic, musculoskeletal, and respiratory therapeutic areas.
image: https://www.novelcare.com/og-image.jpg
layout: provider
modified: '2026-12-25'
name: Novelcare
nav: Providers
network: true
overview: Novelcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Trials, Clinical Research, and Patient Access.
random_paper: 39
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novelcare Domain Security
  slug: novelcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novelcare
tags:
- Company
- Healthcare
- Clinical Trials
- Clinical Research
- Patient Access
- Electronic Health Records
- HIPAA
- Referrals
website: https://www.novelcare.com
---
