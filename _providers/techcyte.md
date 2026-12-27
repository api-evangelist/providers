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
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/techcyte/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/techcyte/llms/techcyte-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/techcyte-llms.txt
- group: agent
  href: https://artifacts.apis.io/techcyte/well-known/techcyte-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/techcyte-well-known.yml
- group: other
  href: https://artifacts.apis.io/techcyte/hosts/techcyte-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/techcyte-hosts.yml
- group: other
  href: https://artifacts.apis.io/techcyte/vendors/techcyte-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/techcyte-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://techcyte.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://techcyte.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.techcyte.com/
- group: auth
  href: https://artifacts.apis.io/techcyte/security/techcyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/techcyte-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://techcyte.com/
coverage:
  checked: '2026-12-23'
  detail: OpenAPI spec URLs redirect to a help page requiring authentication
  evidence:
  - status: 307
    url: https://docs.techcyte.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-23'
description: Techcyte provides a digital pathology platform that combines AI‑assisted image analysis with a cloud‑based workflow for histopathology, cytology, microbiology and hematology. Their Fusion workspace enables pathologists to review cases, collaborate remotely, and leverage AI tools for tasks such as cancer detection, Gram‑stain screening and tissue sampling. The company serves research and clinical labs, offering CE‑marked products in the EU and FDA‑cleared solutions in the US, with a focus on improving diagnostic speed and accuracy. Techcyte also offers a DICOM integration platform and partners with healthcare organizations worldwide.
image: https://techcyte.com/og.jpg
layout: provider
modified: '2026-12-23'
name: Techcyte
nav: Providers
network: true
overview: 'Techcyte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Pathology, Artificial Intelligence, Healthcare, Cloud Platform, and Diagnostics.


  Techcyte''s developer surface includes documentation and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 12.1
      score: 13.2
      weight: 0.15
    base: 12.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Techcyte Domain Security
  slug: techcyte-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: techcyte
tags:
- Digital Pathology
- Artificial Intelligence
- Healthcare
- Cloud Platform
- Diagnostics
website: https://techcyte.com/
---
