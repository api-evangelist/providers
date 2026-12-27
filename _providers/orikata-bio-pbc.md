---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: false
    cli: three_quarters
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted model inference in Noto, the Megure Labs scientific workbench: protein structure prediction, design and analysis runs (ESMFold, OpenFold, RFdiffusion and others) quoted and billed from a worksp'
  name: Noto Hosted Models
  slug: noto-hosted-models
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/orikata-bio-pbc/plans/orikata-bio-pbc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orikata-bio-pbc-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/orikata-bio-pbc/cli/orikata-bio-pbc-cli.yml
  title: ''
  type: CLI
  url: cli/orikata-bio-pbc-cli.yml
- group: other
  href: https://artifacts.apis.io/orikata-bio-pbc/hosts/orikata-bio-pbc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orikata-bio-pbc-hosts.yml
- group: other
  href: https://artifacts.apis.io/orikata-bio-pbc/vendors/orikata-bio-pbc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orikata-bio-pbc-vendors.yml
- group: build
  href: https://artifacts.apis.io/orikata-bio-pbc/packages/orikata-bio-pbc-packages.yml
  title: ''
  type: SDKs
  url: packages/orikata-bio-pbc-packages.yml
- group: build
  href: https://artifacts.apis.io/orikata-bio-pbc/packages/orikata-bio-pbc-packages.yml
  title: ''
  type: Packages
  url: packages/orikata-bio-pbc-packages.yml
- group: company
  title: ''
  type: Website
  url: https://orikata.ai
- group: company
  title: Orikata Bio
  type: Website
  url: https://orikata.bio/
- group: company
  title: Megure Labs
  type: Website
  url: https://megure.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://megure.ai/noto/costs/
- group: start
  title: ''
  type: Login
  url: https://orikata.ai/account/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orikata-bio
- group: build
  title: Megure Labs GitHub
  type: GitHubOrganization
  url: https://github.com/megure-labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orikata.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orikata.ai/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://orikata.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/orikata-bio-pbc/security/orikata-bio-pbc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orikata-bio-pbc-domain-security.yml
created: '2026-12-23'
description: 'Orikata Bio PBC (Orikata Bio Public Benefit Corporation) is a Y Combinator-backed US company developing AI models and methods for biological discovery and protein design. It operates two brands: Orikata Bio (orikata.bio), the discovery brand behind the Ibuki biological world model, the open-source Hikoboshi neural-network bioinformatics runtime, and the Umi protein sequence and Sora protein structure databases; and Megure Labs (megure.ai), the AI4Science software brand behind the Noto hosted scientific workbench and model inference service, the Hataya model compiler, Orihime structured attention and the Kaname agent orchestrator. Noto runs hosted protein-structure and design models billed by workspace credits, with web and API runs at the same rates; its API documentation is available to signed-in workspaces only.'
image: https://orikata.ai/brand/orikata-mark-sakura.svg
layout: provider
modified: '2026-12-23'
name: Orikata Bio PBC
nav: Providers
network: true
overview: 'Orikata Bio PBC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Protein Design, Bioinformatics, and Machine Learning.


  Orikata Bio PBC''s developer surface includes CLI, pricing, and 15 more developer resources.'
plans:
- name: Orikata Bio PBC Plans Pricing
  plan_count: 3
  slug: orikata-bio-pbc-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Orikata Bio PBC Rate Limits
  slug: orikata-bio-pbc-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 23.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orikata Bio PBC Domain Security
  slug: orikata-bio-pbc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: orikata-bio-pbc
tags:
- Company
- Biotechnology
- Protein Design
- Bioinformatics
- Machine Learning
- Scientific Computing
- Open Source
website: https://orikata.ai
---
