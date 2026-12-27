---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: AI‑powered dental documentation API (no public machine‑readable contract discovered)
  name: ToothNote API
  slug: toothnote-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/toothnote-ai/plans/toothnote-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toothnote-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://toothnote.ai/trust/
- group: design
  href: https://artifacts.apis.io/toothnote-ai/conformance/toothnote-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toothnote-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toothnote-ai/llms/toothnote-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toothnote-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/toothnote-ai/well-known/toothnote-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toothnote-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/toothnote-ai/hosts/toothnote-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toothnote-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/toothnote-ai/vendors/toothnote-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toothnote-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.toothnote.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.toothnote.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://toothnote.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.toothnote.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://toothnote.ai/guides/
- group: company
  title: ''
  type: Blog
  url: https://toothnote.ai/blog/
- group: auth
  href: https://artifacts.apis.io/toothnote-ai/security/toothnote-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/toothnote-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/toothnote-ai/security/toothnote-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toothnote-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toothnote.ai/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the provider's documented hosts.
  evidence:
  - status: 200
    url: https://toothnote.ai/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: ToothNote.ai provides AI‑powered dental documentation tools that generate clinical notes, referral letters, patient summaries, and practice workflow documents. It integrates with practice management systems, offers cloud storage, specialty charting, and scheduling features to streamline dental specialist workflows. The platform targets dental specialists, periodontists, oral surgeons, and endodontists, delivering AI‑enhanced efficiency for dental practices.
image: https://toothnote.ai/og-toothnote-ai.png
layout: provider
modified: '2026-11-26'
name: ToothNote.ai
nav: Providers
network: true
overview: 'ToothNote.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Artificial Intelligence, Healthcare, Documentation, and Workflows.


  ToothNote.ai''s developer surface includes pricing, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: ToothNote.ai Plans Pricing
  plan_count: 3
  slug: toothnote-ai-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 12.1
      score: 18.6
      weight: 0.15
    base: 25.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ToothNote.ai Domain Security
  slug: toothnote-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: ToothNote.ai Trust Center
  slug: toothnote-ai-trust-center
  summary_line: SOC 2, HIPAA
slug: toothnote-ai
tags:
- Dental
- Artificial Intelligence
- Healthcare
- Documentation
- Workflows
website: https://toothnote.ai/
---
