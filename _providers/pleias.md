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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/pleias/hosts/pleias-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pleias-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pleias/security/pleias-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pleias-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pleias.ai/
- group: company
  title: ''
  type: Blog
  url: https://pleias.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pleias
- group: other
  title: ''
  type: Leadership
  url: https://pleias.ai/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pleias.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pleias.ai/gdpr
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/PleIAs
coverage:
  checked: '2026-11-24'
  detail: Pleias ships open-weight models and datasets on Hugging Face (huggingface.co/PleIAs) but pleias.ai has no API docs, pricing or llms.txt, and api.pleias.ai does not resolve.
  evidence:
  - status: 200
    url: https://pleias.ai/
  - status: 404
    url: https://pleias.ai/llms.txt
  - status: 404
    url: https://pleias.ai/pricing
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Pleias is a French AI research lab building small, open, ethically-trained language models (such as the Pleias and Baguettotron families) and open training corpora like Common Corpus, distributed through Hugging Face and GitHub. It publishes models and datasets rather than a hosted developer API; no public API documentation, OpenAPI, MCP server or SDK package was found on pleias.ai or pleias.fr.
layout: provider
modified: '2026-11-24'
name: Pleias
nav: Providers
network: true
overview: 'Pleias is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Language Models, Open Source, and Datasets.


  Pleias'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 9.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pleias Domain Security
  slug: pleias-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: pleias
tags:
- Company
- Artificial Intelligence
- Language Models
- Open Source
- Datasets
- France
website: https://pleias.ai/
---
