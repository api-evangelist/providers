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
- group: agent
  href: https://artifacts.apis.io/inktree-ai/llms/inktree-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inktree-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/inktree-ai/hosts/inktree-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inktree-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inktree.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inktree.ai/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://inktree.ai/guides/preserve-family-history
- group: auth
  href: https://artifacts.apis.io/inktree-ai/security/inktree-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inktree-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inktree.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://inktree.ai/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: InkTree is a voice‑first family storytelling platform that helps users record and preserve family memories through AI‑guided phone calls. The service offers a private archive where parents' voices and stories are captured, stored securely, and can be accessed later. InkTree aims to make intergenerational storytelling easy, accessible, and lasting, leveraging conversational AI to guide callers through meaningful prompts and ensuring the recordings are kept in a secure, private family archive.
image: https://framerusercontent.com/assets/MZQH2ptxghz36pngMjTjgUnESY0.png
layout: provider
modified: '2026-11-12'
name: InkTree
nav: Providers
network: true
overview: 'InkTree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Family Stories, Voice AI, Recording, and Privacy.


  InkTree''s developer surface includes documentation and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 17.9
      score: 9.6
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inktree-ai/inktree-ai-2026-12-08T220609.png
security:
- kind: domain-security
  name: InkTree Domain Security
  slug: inktree-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inktree-ai
tags:
- Company
- Family Stories
- Voice AI
- Recording
- Privacy
website: https://inktree.ai/
---
