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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/morphle-labs/llms/morphle-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morphle-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/morphle-labs/well-known/morphle-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morphle-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/morphle-labs/hosts/morphle-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/morphle-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/morphle-labs/vendors/morphle-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/morphle-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://morphlelabs.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morphlelabs.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/morphle-labs/security/morphle-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morphle-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morphlelabs.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.morphlelabs.com/mcp/v1
  - status: 200
    url: https://morphlelabs.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Morphle Labs Inc. develops robotic microtomes and whole slide image scanners to automate cancer diagnostics. Their products like Robotome RTM40, Morpholens scanners, and HemoLens streamline slide preparation, data entry, and AI analysis, reducing bottlenecks in pathology labs. The company offers a knowledge hub, blogs, case studies, and certifications, targeting labs and research institutions seeking high‑throughput digital pathology solutions.
layout: provider
modified: '2026-12-22'
name: Morphle Labs
nav: Providers
network: true
overview: Morphle Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Digital Pathology, Medical Devices, and Artificial Intelligence.
random_paper: 22
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance:
    mcp: unknown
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
  name: Morphle Labs Domain Security
  slug: morphle-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: morphle-labs
tags:
- Company
- Robotics
- Digital Pathology
- Medical Devices
- Artificial Intelligence
website: https://morphlelabs.com
---
