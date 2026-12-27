---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: GrowthSpace Agentic Access
  operation_count: 12
  slug: growthspace-agentic-access
  summary_line: 12 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://public-api-management-dot-growthspace-246311.oa.r.appspot.com
  baseurl_source: declared
  description: The Admin API from GrowthSpace — 6 operation(s) for admin.
  name: GrowthSpace Admin API
  slug: growthspace-admin-api
- baseURL: https://public-api-management-dot-growthspace-246311.oa.r.appspot.com
  baseurl_source: declared
  description: The Ah API from GrowthSpace — 1 operation(s) for ah.
  name: GrowthSpace Ah API
  slug: growthspace-ah-api
- baseURL: https://public-api-management-dot-growthspace-246311.oa.r.appspot.com
  baseurl_source: declared
  description: The @growthspace Engineering/public Api Management API from GrowthSpace — 1 operation(s) for @growthspace engineering/public api management.
  name: GrowthSpace @growthspace Engineering/public Api Management API
  slug: growthspace-growthspace-engineering-public-api-management-api
- baseURL: https://public-api-management-dot-growthspace-246311.oa.r.appspot.com
  baseurl_source: declared
  description: The Healthz API from GrowthSpace — 1 operation(s) for healthz.
  name: GrowthSpace Healthz API
  slug: growthspace-healthz-api
- baseURL: https://public-api-management-dot-growthspace-246311.oa.r.appspot.com
  baseurl_source: declared
  description: The Public API from GrowthSpace — 1 operation(s) for public.
  name: GrowthSpace Public API
  slug: growthspace-public-api
- baseURL: https://public-api-management-dot-growthspace-246311.oa.r.appspot.com
  baseurl_source: declared
  description: The Up Time Check API from GrowthSpace — 1 operation(s) for up time check.
  name: GrowthSpace Up Time Check API
  slug: growthspace-up-time-check-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/growthspace/overlays/growthspace-public-api-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/growthspace-public-api-management-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/growthspace/agentic-access/growthspace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/growthspace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/growthspace/security/growthspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growthspace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.growthspace.com/
- group: start
  title: ''
  type: Login
  url: https://app.growthspace.com/
- group: company
  title: ''
  type: Blog
  url: https://www.growthspace.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.growthspace.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.growthspace.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.growthspace.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/growthspace-engineering
- group: operate
  title: ''
  type: StatusPage
  url: https://status.growthspace.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.growthspace.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/growthspaceus/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Growthspaceus
- group: auth
  href: https://artifacts.apis.io/growthspace/scopes/growthspace-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/growthspace-scopes.yml
- group: auth
  href: https://artifacts.apis.io/growthspace/authentication/growthspace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/growthspace-authentication.yml
- group: design
  href: https://artifacts.apis.io/growthspace/conventions/growthspace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/growthspace-conventions.yml
- group: design
  href: https://artifacts.apis.io/growthspace/errors/growthspace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/growthspace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/growthspace/lifecycle/growthspace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/growthspace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/growthspace/conformance/growthspace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/growthspace-conformance.yml
- group: build
  href: https://artifacts.apis.io/growthspace/packages/growthspace-packages.yml
  title: ''
  type: Packages
  url: packages/growthspace-packages.yml
- group: design
  href: https://artifacts.apis.io/growthspace/components/growthspace-components.yml
  title: ''
  type: Components
  url: components/growthspace-components.yml
- group: design
  href: https://artifacts.apis.io/growthspace/data-model/growthspace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/growthspace-data-model.yml
- group: agent
  href: https://artifacts.apis.io/growthspace/llms/growthspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growthspace-llms.txt
- group: commercial
  href: https://artifacts.apis.io/growthspace/plans/growthspace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growthspace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/growthspace/rate-limits/growthspace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/growthspace-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/growthspace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/growthspace/terms/growthspace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/growthspace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/growthspace/privacy/growthspace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/growthspace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/growthspace/compliance/growthspace-compliance.yml
  title: ''
  type: Attestations
  url: compliance/growthspace-compliance.yml
- group: other
  href: https://artifacts.apis.io/growthspace/eligibility/growthspace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/growthspace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/growthspace/ai-preferences/growthspace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/growthspace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/growthspace/data-license/growthspace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/growthspace-data-license.yml
created: '2026-08-22'
description: Growthspace is a precision skill development platform for enterprise learning and talent teams. Using AI-driven matching it pairs individual employees and cohorts with a network of more than 2,800 vetted domain experts across 65+ countries and 80+ skill sets, then runs and measures the resulting development sprints — 1:1 skill development, group skill development, workshops, internal and external mentoring, and the ExpertX on-demand expert surface. The platform handles skill-gap assessment, program execution, scheduling, and outcome measurement in one place, with native integrations into HRIS systems, Microsoft Viva Learning, Slack, Zoom and Teams. Growthspace runs a Public API whose OAuth-style applications, scopes and tokens are provisioned from the admin console; the scope catalogue covers programs, participants, workshops, company, reporting and integration surfaces in read and write variants. Headquartered in New York with customers including Siemens, Microsoft, EY and
  Johnson & Johnson.
image: https://cdn.prod.website-files.com/685bf37fcc056cf0bb7be4d1/68d6feb8a89f53402a0a9c26_Frame%20626177.avif
layout: provider
modified: '2026-08-22'
name: GrowthSpace
nav: Providers
network: true
overview: 'GrowthSpace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Admin API, Ah API, @growthspace Engineering/public Api Management API, and 3 more. Tagged areas include Company, Learning and Development, Talent Development, Human Resources, and Coaching.


  The GrowthSpace catalog on APIs.io includes 1 Spectral governance ruleset.


  GrowthSpace''s developer surface includes engineering blog, support, YouTube channel, authentication, and 29 more developer resources.'
plans:
- name: GrowthSpace Plans Pricing
  plan_count: 0
  slug: growthspace-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: GrowthSpace Rate Limits
  slug: growthspace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: GrowthSpace API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: growthspace-rules
scopes:
- name: GrowthSpace Scopes
  scope_count: 11
  slug: growthspace-scopes
  summary_line: 11 scopes
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 18.8
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.71
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 35.3
    developer_ergonomics: 27.3
    discoverability: 66.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/growthspace/growthspace-2026-09-02T145640.png
security:
- kind: authentication
  name: GrowthSpace Authentication
  slug: growthspace-authentication
  summary_line: bearer-token/client-credentials · 1 scheme
- kind: domain-security
  name: GrowthSpace Domain Security
  slug: growthspace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: growthspace-provision-public-api-app
  slug: growthspace-provision-public-api-app
  url: https://artifacts.apis.io/growthspace/skills/growthspace-provision-public-api-app.md
- name: growthspace-rotate-public-api-token
  slug: growthspace-rotate-public-api-token
  url: https://artifacts.apis.io/growthspace/skills/growthspace-rotate-public-api-token.md
slug: growthspace
tags:
- Company
- Learning and Development
- Talent Development
- Human Resources
- Coaching
- Employee Experience
- Skills
- Workforce
- Enterprise Software
- Artificial Intelligence
website: https://www.growthspace.com/
---
