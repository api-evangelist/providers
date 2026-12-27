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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.nestgenomics.com/security/
- group: other
  href: https://artifacts.apis.io/nest-genomics/hosts/nest-genomics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nest-genomics-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nestgenomics.com/tos/
- group: auth
  title: ''
  type: Security
  url: https://www.nestgenomics.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nestgenomics.com/privacy/
- group: auth
  href: https://artifacts.apis.io/nest-genomics/security/nest-genomics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nest-genomics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nest-genomics/security/nest-genomics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nest-genomics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nest-genomics/security/nest-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nest-genomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nestgenomics.com
coverage:
  checked: '2026-12-23'
  detail: Documentation pages exist but no machine-readable API spec was found.
  evidence:
  - status: 404
    url: https://api.nestgenomics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Nest Genomics is an AI-native platform that enables health systems to integrate genomic care into routine patient journeys. By providing tools for risk identification, decision support, and lifelong personalized care, the company aims to make genomics a standard part of clinical workflows. The platform is HIPAA‑compliant, SOC 2 Type II certified, lab‑agnostic, and integrates with electronic medical records, helping clinicians deliver earlier, evidence‑based interventions.
layout: provider
modified: '2026-12-23'
name: Nest Genomics
nav: Providers
network: true
overview: Nest Genomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Healthcare, and Artificial Intelligence.
random_paper: 20
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    base: 10.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nest Genomics Domain Security
  slug: nest-genomics-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Nest Genomics Vulnerability Disclosure
  slug: nest-genomics-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nest Genomics Trust Center
  slug: nest-genomics-trust-center
  summary_line: HIPAA
slug: nest-genomics
tags:
- Company
- Genomics
- Healthcare
- Artificial Intelligence
website: https://nestgenomics.com
---
