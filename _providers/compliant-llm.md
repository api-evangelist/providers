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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/compliant-llm/vendors/compliant-llm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compliant-llm-vendors.yml
- group: other
  href: https://artifacts.apis.io/compliant-llm/hosts/compliant-llm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compliant-llm-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compliantllm.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/fiddlecube/compliant-llm/tree/main/docs
- group: company
  title: ''
  type: Blog
  url: https://compliantllm.com/blog
- group: auth
  href: https://artifacts.apis.io/compliant-llm/security/compliant-llm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compliant-llm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.compliantllm.com/
coverage:
  checked: '2026-12-14'
  detail: Provider's website serves HTML pages without machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.compliantllm.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Compliant-LLM provides an AI security and compliance platform for enterprises, offering automated risk assessment, red‑teaming, and alignment with DHS/CISA and NIST AI RMF requirements. The solution integrates real‑time monitoring of generative AI models, enforces policy controls, and generates compliance reports to help organizations meet regulatory standards while safely deploying large language models.
image: https://app.fiddlecube.ai/opengraph-image.jpg?536810af0244d671
layout: provider
modified: '2026-12-14'
name: Compliant-LLM
nav: Providers
network: true
overview: 'Compliant-LLM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Compliance, Enterprise, and Generative AI.


  Compliant-LLM''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.78
      facet: regulatory
      mean: 17.9
      score: 6.0
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.06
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Compliant-LLM Domain Security
  slug: compliant-llm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: compliant-llm
tags:
- Artificial Intelligence
- Security
- Compliance
- Enterprise
- Generative AI
- Company
website: https://www.compliantllm.com/
---
