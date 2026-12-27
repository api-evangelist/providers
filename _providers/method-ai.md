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
  type: Blog
  url: https://mthd.ai/blog/
- group: agent
  href: https://artifacts.apis.io/method-ai/llms/method-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/method-ai-llms.txt
- group: other
  title: ''
  type: Leadership
  url: https://mthd.ai/leadership/
- group: other
  href: https://artifacts.apis.io/method-ai/hosts/method-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/method-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/method-ai/vendors/method-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/method-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/method-ai/security/method-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/method-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mthd.ai
coverage:
  checked: '2026-12-23'
  detail: OpenAPI spec endpoint https://api.mthd.ai/openapi.json returned no content or error, indicating no machine-readable spec is available.
  evidence:
  - status: error
    url: https://api.mthd.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Method AI develops AI‑guided surgical ultrasound technology that creates real‑time 3D subsurface maps to assist surgeons during procedures. By integrating advanced imaging with AI‑generated surgical plans, the platform aims to improve cancer‑free survival rates, reduce operative complications, and lower healthcare costs. The company targets hospitals and surgical centers seeking enhanced outcomes for oncology and minimally invasive surgeries.
image: https://methodsurgical.ai/wp-content/uploads/2025/12/method_doc.png
layout: provider
modified: '2026-12-15'
name: Method AI
nav: Providers
network: true
overview: 'Method AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Surgical, Healthcare, and Imaging.


  Method AI''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 1.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Method AI Domain Security
  slug: method-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: method-ai
tags:
- Company
- Artificial Intelligence
- Surgical
- Healthcare
- Imaging
website: https://mthd.ai
---
