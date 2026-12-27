---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API-key authenticated job platform behind AminoAnalytica's Amina CLI (PyPI amina-cli, author support@aminoanalytica.com), used to submit protein engineering tools (RFdiffusion, ProteinMPNN, Boltz-2, D
  name: Amina Protein Engineering Platform
  slug: amina-platform
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/aminoanalytica/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/aminoanalytica/cli/aminoanalytica-cli.yml
  title: ''
  type: CLI
  url: cli/aminoanalytica-cli.yml
- group: auth
  href: https://artifacts.apis.io/aminoanalytica/authentication/aminoanalytica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aminoanalytica-authentication.yml
- group: other
  href: https://artifacts.apis.io/aminoanalytica/hosts/aminoanalytica-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aminoanalytica-hosts.yml
- group: build
  href: https://artifacts.apis.io/aminoanalytica/integrations/aminoanalytica-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aminoanalytica-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aminoanalytica/vendors/aminoanalytica-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aminoanalytica-vendors.yml
- group: build
  href: https://artifacts.apis.io/aminoanalytica/packages/aminoanalytica-packages.yml
  title: ''
  type: SDKs
  url: packages/aminoanalytica-packages.yml
- group: build
  href: https://artifacts.apis.io/aminoanalytica/packages/aminoanalytica-packages.yml
  title: ''
  type: Packages
  url: packages/aminoanalytica-packages.yml
- group: auth
  href: https://artifacts.apis.io/aminoanalytica/security/aminoanalytica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aminoanalytica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aminoanalytica.com
- group: company
  title: ''
  type: Blog
  url: https://blog.aminoanalytica.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aminoanalytica.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aminoanalytica
created: '2026-12-09'
description: AminoAnalytica (AminoAnalytica Inc.) is a Y Combinator-backed biodefense company that uses autonomous, AI-driven computational design to develop validated, field-ready point-of-care diagnostics for emerging biological threats in days rather than 12+ months, aiming to shift pandemic response from crisis reaction to early prevention. Its chief scientist leads the computational bionanotechnology group at Imperial College London. No public API, developer portal or documentation is published.
image: https://www.aminoanalytica.com/assets/social-card.png
layout: provider
modified: '2026-12-09'
name: AminoAnalytica
nav: Providers
network: true
overview: 'AminoAnalytica is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biodefense, Diagnostics, Biotechnology, and Artificial Intelligence.


  AminoAnalytica''s developer surface includes CLI, authentication, engineering blog, and 10 more developer resources.'
plans:
- name: AminoAnalytica Plans Pricing
  plan_count: 0
  slug: aminoanalytica-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: AminoAnalytica Rate Limits
  slug: aminoanalytica-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 15.1
      score: 9.9
      weight: 0.15
    base: 17.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.55
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AminoAnalytica Authentication
  slug: aminoanalytica-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AminoAnalytica Domain Security
  slug: aminoanalytica-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: amina-de-novo-protein-binder-design
  slug: aminoanalytica-amina-de-novo-protein-binder-design
  url: https://artifacts.apis.io/aminoanalytica/skills/aminoanalytica-amina-de-novo-protein-binder-design.md
- name: amina-init
  slug: aminoanalytica-amina-init
  url: https://artifacts.apis.io/aminoanalytica/skills/aminoanalytica-amina-init.md
slug: aminoanalytica
tags:
- Company
- Biodefense
- Diagnostics
- Biotechnology
- Artificial Intelligence
- Pandemic Preparedness
website: https://www.aminoanalytica.com
---
