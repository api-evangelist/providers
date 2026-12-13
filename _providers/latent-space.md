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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.latentspace.co/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/latentspaceai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/latentspaceai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/latentspaceai
- group: company
  title: ''
  type: Investors
  url: https://www.generalcatalyst.com/companies/latent-space
- group: auth
  href: https://artifacts.apis.io/latent-space/security/latent-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latent-space-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/latent-space/well-known/latent-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latent-space-well-known.yml
- group: agent
  href: https://artifacts.apis.io/latent-space/llms/latent-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latent-space-llms.txt
created: '2026-07-17'
description: 'Latent Space is an artificial intelligence company building generative models for businesses and creatives, described by General Catalyst as creating "AI technology for predictive analytics and data-driven insights." The company raised a Series A from Greylock and General Catalyst and is listed in the General Catalyst portfolio under the Artificial Intelligence industry in North America. As of a July 2026 probe, Latent Space publishes no developer surface: the company domain latentspace.co returns an HTTP 302 redirect to its X/Twitter profile for every path probed, no docs/api/developer/app/status subdomains resolve in DNS, there are no /.well-known/ discovery documents, no llms.txt, and no public repositories under its GitHub organization. This profile therefore records verified company identity and domain posture only — no API, SDK, or documentation artifacts exist to harvest.'
image: https://pbs.twimg.com/profile_images/1168960746237112320/hUVM_19-_400x400.jpg
layout: provider
modified: '2026-07-19'
name: Latent Space
nav: Providers
network: true
overview: Latent Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Machine Learning, and Predictive Analytics.
random_paper: 13
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.48
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latent-space/latent-space-2026-07-25T224600.png
security:
- kind: domain-security
  name: Latent Space Domain Security
  slug: latent-space-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: latent-space
tags:
- Company
- Artificial Intelligence
- Generative AI
- Machine Learning
- Predictive Analytics
- North America
website: https://www.latentspace.co/
---
