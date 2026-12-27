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
  href: https://artifacts.apis.io/cognitio-labs/hosts/cognitio-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cognitio-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/cognitio-labs/vendors/cognitio-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cognitio-labs-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cognitioiq.com/privacypolicy
- group: auth
  href: https://artifacts.apis.io/cognitio-labs/security/cognitio-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognitio-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cognitioiq.com
created: '2026-12-14'
description: Cognitio Labs provides an AI‑powered back‑office platform for food product quality teams, automating document processing, compliance checks, and audit preparation. Their solution ingests supplier documents, lab results, and regulatory standards to generate compliant Certificates of Analysis, compare specifications, and streamline questionnaire responses, dramatically reducing manual effort and turnaround time for manufacturers and distributors.
image: https://flairtechgroup.com/background_transparent_new_logo_cropped.png
layout: provider
modified: '2026-12-14'
name: Cognitio Labs
nav: Providers
network: true
overview: Cognitio Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Food Tech, Quality, and Compliance.
random_paper: 3
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.35
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cognitio Labs Domain Security
  slug: cognitio-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cognitio-labs
tags:
- Company
- Artificial Intelligence
- Food Tech
- Quality
- Compliance
website: https://cognitioiq.com
---
