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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 7.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 149
  human_in_the_loop: 0
  name: LanzaTech Agentic Access
  operation_count: 264
  slug: lanzatech-agentic-access
  summary_line: 264 operations · 149 acting
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the LanzaTech website at lanzatech.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: LanzaTech Website (WordPress REST)
  slug: lanzatech-com-website-wordpress-rest
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/lanzatech/rules/lanzatech-rules.yml
  title: ''
  type: Spectral
  url: rules/lanzatech-rules.yml
- group: design
  href: https://artifacts.apis.io/lanzatech/json-ld/lanzatech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lanzatech-context.jsonld
- group: design
  href: https://artifacts.apis.io/lanzatech/vocabulary/lanzatech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lanzatech-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/lanzatech/hosts/lanzatech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lanzatech-hosts.yml
- group: other
  href: https://artifacts.apis.io/lanzatech/overlays/lanzatech-wordpress-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lanzatech-wordpress-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lanzatech/agentic-access/lanzatech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lanzatech-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://lanzatech.com/
- group: company
  title: ''
  type: About
  url: https://lanzatech.com/about/
- group: company
  title: ''
  type: Blog
  url: https://lanzatech.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://lanzatech.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://lanzatech.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lanzatech.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lanzatech.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LanzaTech
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.lanzatech.com/
- group: other
  title: ''
  type: Sitemap
  url: https://lanzatech.com/wp-sitemap.xml
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/lanzatech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lanzatech
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/LanzaTech/videos
- group: auth
  href: https://artifacts.apis.io/lanzatech/authentication/lanzatech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lanzatech-authentication.yml
- group: design
  href: https://artifacts.apis.io/lanzatech/conventions/lanzatech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lanzatech-conventions.yml
- group: design
  href: https://artifacts.apis.io/lanzatech/errors/lanzatech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lanzatech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lanzatech/data-model/lanzatech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lanzatech-data-model.yml
- group: design
  href: https://artifacts.apis.io/lanzatech/lifecycle/lanzatech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lanzatech-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lanzatech/conformance/lanzatech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lanzatech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lanzatech/well-known/lanzatech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lanzatech-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lanzatech/mcp/lanzatech-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lanzatech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lanzatech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/lanzatech/security/lanzatech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lanzatech-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lanzatech/terms/lanzatech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lanzatech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lanzatech/privacy/lanzatech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lanzatech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lanzatech/eligibility/lanzatech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lanzatech-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lanzatech/data-license/lanzatech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lanzatech-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: No machine‑readable API contract was found; the site provides only a WordPress REST endpoint and lacks OpenAPI or other specs.
  evidence:
  - status: 200
    url: https://lanzatech.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: LanzaTech is a carbon‑recycling company that transforms waste carbon streams from heavy‑industry sites into fuels, chemicals and sustainable aviation fuel using proprietary gas‑fermentation bacteria. The technology retrofits steel mills, ferro‑alloy plants, landfills and other facilities with bioreactors that convert off‑gases into ethanol and other intermediates, marketed under the CarbonSmart brand. Operating commercial plants in China, India and Belgium, LanzaTech is expanding with the Porsgrunn CCUS project in Norway alongside Eramet and collaborates with LanzaJet on SAF production. While no public developer program exists, the company’s website lanzatech.com runs on WordPress and offers a fully public, unauthenticated WordPress REST API exposing custom content types such as news, employees, board members, downloads and testimonials.
image: https://lanzatech.com/wp-content/uploads/2022/02/LT-Logo-Navy.svg
jsonld:
- class_count: 1
  name: Lanzatech Context
  property_count: 3
  slug: lanzatech-context
layout: provider
modified: '2026-07-19'
name: LanzaTech
nav: Providers
network: true
overview: 'LanzaTech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Capture, Climate Tech, Sustainability, and Synthetic Biology.


  The LanzaTech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LanzaTech''s developer surface includes engineering blog, support, YouTube channel, authentication, and 29 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 0
  name: LanzaTech Rate Limits
  slug: lanzatech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: LanzaTech API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 4
  slug: lanzatech-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 13.2
      score: 16.0
      weight: 0.15
    base: 23.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.77
  coverage:
    artifact_dirs: 36
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 9.9
    developer_ergonomics: 29.7
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 23.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lanzatech/lanzatech-2026-07-25T224527.png
security:
- kind: authentication
  name: LanzaTech Authentication
  slug: lanzatech-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LanzaTech Domain Security
  slug: lanzatech-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: map-lanzatech-leadership-and-board
  slug: lanzatech-people-and-governance
  url: https://artifacts.apis.io/lanzatech/skills/lanzatech-people-and-governance.md
- name: research-lanzatech-from-its-own-content-api
  slug: lanzatech-research-company
  url: https://artifacts.apis.io/lanzatech/skills/lanzatech-research-company.md
slug: lanzatech
tags:
- Company
- Carbon Capture
- Climate Tech
- Sustainability
- Synthetic Biology
- Energy
- Chemicals
- Sustainable Aviation Fuel
- Manufacturing
- Content
website: https://lanzatech.com/
---
