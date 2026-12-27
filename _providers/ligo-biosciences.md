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
    auth_clarity: false
    cli: three_quarters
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/ligo-biosciences/cli/ligo-biosciences-cli.yml
  title: ''
  type: CLI
  url: cli/ligo-biosciences-cli.yml
- group: other
  href: https://artifacts.apis.io/ligo-biosciences/hosts/ligo-biosciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ligo-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/ligo-biosciences/vendors/ligo-biosciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ligo-biosciences-vendors.yml
- group: build
  href: https://artifacts.apis.io/ligo-biosciences/packages/ligo-biosciences-packages.yml
  title: ''
  type: SDKs
  url: packages/ligo-biosciences-packages.yml
- group: build
  href: https://artifacts.apis.io/ligo-biosciences/packages/ligo-biosciences-packages.yml
  title: ''
  type: Packages
  url: packages/ligo-biosciences-packages.yml
- group: auth
  href: https://artifacts.apis.io/ligo-biosciences/security/ligo-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ligo-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ligo.bio/
- group: company
  title: Building Artios (research notes)
  type: Blog
  url: https://research.ligo.bio/posts/building-artios/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ligo-Biosciences
- group: operate
  title: Contact Us
  type: Support
  url: https://ligo.bio/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ligo.bio/legal/privacy.html
- group: other
  title: ''
  type: Leaderboards
  url: https://ligo.bio/leaderboards/
created: '2026-12-23'
description: Ligo Biosciences is a protein design company backed by Y Combinator. Its research site publishes notes on AI-driven protein design, including Artios, its atom-level enzyme scaffolding and ligand-aware sequence design system, benchmarks developed with OpenAI on how AI agents handle wet-lab science and cryo-EM structure solving, agent protein-folding evaluations, and public leaderboards. It publishes open-source code, including Artios and an AlphaFold3 repository, on GitHub. No public API is documented.
image: https://ligo.bio/assets/research-home/ligo-logo-9a3922fcbb76.png
layout: provider
modified: '2026-12-23'
name: Ligo Biosciences
nav: Providers
network: true
overview: 'Ligo Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Protein Design, Artificial Intelligence, and Enzyme Engineering.


  Ligo Biosciences'' developer surface includes CLI, engineering blog, support, and 9 more developer resources.'
plans:
- name: Ligo Biosciences Plans Pricing
  plan_count: 0
  slug: ligo-biosciences-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Ligo Biosciences Rate Limits
  slug: ligo-biosciences-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 11.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ligo Biosciences Domain Security
  slug: ligo-biosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ligo-biosciences
tags:
- Company
- Biotechnology
- Protein Design
- Artificial Intelligence
- Enzyme Engineering
- Research
- Open Source
website: https://ligo.bio/
---
