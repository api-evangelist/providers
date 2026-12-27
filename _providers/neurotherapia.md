---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A remote, anonymous Model Context Protocol server served from the NeuroTherapia corporate domain at /_api/mcp. It is provisioned by the Wix website platform rather than authored by NeuroTherapia, and '
  name: NeuroTherapia Site MCP
  slug: neurotherapia-site-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/neurotherapia/security/neurotherapia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurotherapia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neurotherapia.com/
- group: operate
  title: ''
  type: Support
  url: https://www.neurotherapia.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.neurotherapia.com/company-news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.neurotherapia.com/blog-feed.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neurotherapia.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neurotherapia.com/privacy
- group: agent
  href: https://artifacts.apis.io/neurotherapia/llms/neurotherapia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neurotherapia-llms.txt
- group: agent
  href: https://artifacts.apis.io/neurotherapia/mcp/neurotherapia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neurotherapia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/neurotherapia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/neurotherapia/authentication/neurotherapia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neurotherapia-authentication.yml
- group: design
  href: https://artifacts.apis.io/neurotherapia/conventions/neurotherapia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neurotherapia-conventions.yml
- group: design
  href: https://artifacts.apis.io/neurotherapia/conformance/neurotherapia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neurotherapia-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/neurotherapia/plans/neurotherapia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neurotherapia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/neurotherapia/rate-limits/neurotherapia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neurotherapia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neurotherapia/terms/neurotherapia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neurotherapia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neurotherapia/privacy/neurotherapia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neurotherapia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neurotherapia/eligibility/neurotherapia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neurotherapia-eligibility.yml
created: '2026-08-26'
description: 'NeuroTherapia, Inc. is a clinical-stage, privately held biotechnology company spun out of the Cleveland Clinic in 2015 by physician-scientists Mohamed Naguib and Joseph Foss. Headquartered in Gates Mills, Ohio, it develops oral small-molecule drugs targeting neuroinflammatory conditions of the central nervous system, including Alzheimer''s disease, Parkinson''s disease, ALS and neuropathic pain. Its lead candidate NTRX-07 is an orally available selective cannabinoid type 2 (CB2) receptor agonist that restores normal microglial function, reducing neuroinflammation and amyloid-beta levels while improving synaptic plasticity, learning and memory in preclinical models; the company has completed a Phase 2a trial in Alzheimer''s patients and holds EMA approval for a Phase 2 trial. NeuroTherapia is a therapeutics developer, not a software or API vendor: it publishes no developer program, no product API and no SDKs. Its only machine-readable surface is the Wix-platform site MCP server
  and llms.txt it serves from its own corporate domain.'
image: https://static.wixstatic.com/media/f2ff6e_19fb09e81a294b0ea0376a869b29bf0a~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.neurotherapia.com over HTTP; 10 tools listed.
  name: NeuroTherapia, Inc.
  slug: neurotherapia-inc
modified: '2026-08-26'
name: NeuroTherapia
nav: Providers
network: true
overview: 'NeuroTherapia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Pharmaceuticals, Life Sciences, Health, and Clinical Trials.


  NeuroTherapia''s developer surface includes support, engineering blog, authentication, and 15 more developer resources.'
plans:
- name: NeuroTherapia Plans Pricing
  plan_count: 0
  slug: neurotherapia-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: NeuroTherapia Rate Limits
  slug: neurotherapia-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.7
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neurotherapia/neurotherapia-2026-09-02T150739.png
security:
- kind: authentication
  name: NeuroTherapia Authentication
  slug: neurotherapia-authentication
  summary_line: none/bearer-visitor-token · 2 schemes
- kind: domain-security
  name: NeuroTherapia Domain Security
  slug: neurotherapia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Query NeuroTherapia public site content over MCP
  slug: neurotherapia-query-site-content
  url: https://artifacts.apis.io/neurotherapia/skills/neurotherapia-query-site-content.md
slug: neurotherapia
tags:
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Health
- Clinical Trials
- Neuroscience
- Drug Discovery
- Alzheimers Disease
- Company
website: https://www.neurotherapia.com/
---
