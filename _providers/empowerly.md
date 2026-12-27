---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://status.empowerly.com/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Read-only, unauthenticated JSON status API served from Empowerly's own status subdomain by Atlassian Statuspage. Exposes the overall page status indicator, the component roster (currently a single "Em
  name: Empowerly Status API
  slug: empowerly-status-api
- baseURL: https://status.empowerly.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The individual platform components Empowerly reports on.
  name: Empowerly Components API
  slug: empowerly-components-api
- baseURL: https://status.empowerly.com/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Incident history and currently unresolved incidents.
  name: Empowerly Incidents API
  slug: empowerly-incidents-api
- baseURL: https://status.empowerly.com/api/v2
  baseurl_source: declared
  conformant_ops: 3
  description: Scheduled maintenance windows.
  name: Empowerly Maintenance API
  slug: empowerly-maintenance-api
artifact_total: 13
collections:
- collection_type: open
  name: Empowerly Status API
  slug: open-empowerly-status-api
common:
- group: auth
  href: https://artifacts.apis.io/empowerly/security/empowerly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/empowerly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/empowerly/security/empowerly-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/empowerly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/empowerly/security/empowerly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empowerly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://empowerly.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/empowerly_stock/
- group: company
  title: ''
  type: Blog
  url: https://empowerly.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://empowerly.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://empowerly.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://empowerly.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.empowerly.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/empowerly
- group: operate
  title: ''
  type: StatusPage
  url: https://status.empowerly.com/
- group: design
  href: https://artifacts.apis.io/empowerly/lifecycle/empowerly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/empowerly-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/empowerly/security/empowerly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/empowerly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/empowerly/security/empowerly-trust-center.yml
  title: ''
  type: Compliance
  url: security/empowerly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/empowerly/authentication/empowerly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/empowerly-authentication.yml
- group: design
  href: https://artifacts.apis.io/empowerly/conventions/empowerly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/empowerly-conventions.yml
- group: design
  href: https://artifacts.apis.io/empowerly/conformance/empowerly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/empowerly-conformance.yml
- group: design
  href: https://artifacts.apis.io/empowerly/errors/empowerly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/empowerly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/empowerly/data-model/empowerly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/empowerly-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/empowerly/plans/empowerly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/empowerly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/empowerly/rate-limits/empowerly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/empowerly-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/empowerly/packages/empowerly-packages.yml
  title: ''
  type: Packages
  url: packages/empowerly-packages.yml
- group: agent
  href: https://artifacts.apis.io/empowerly/llms/empowerly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/empowerly-llms.txt
- group: agent
  href: https://artifacts.apis.io/empowerly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/empowerly/well-known/empowerly-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/empowerly-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/empowerly/terms/empowerly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/empowerly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/empowerly/privacy/empowerly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/empowerly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/empowerly/compliance/empowerly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/empowerly-compliance.yml
- group: other
  href: https://artifacts.apis.io/empowerly/eligibility/empowerly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/empowerly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/empowerly/ai-preferences/empowerly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/empowerly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/empowerly/data-license/empowerly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/empowerly-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Empowerly runs a live production API host (api.empowerly.com/health returns 200 "Empowerly Production API is up and running") purely as the private backend for its student web portal, and publishes nothing around it — no developer portal, no docs, no spec, no SDKs, no GitHub org; developer.empowerly.com and docs.empowerly.com do not even resolve.
  evidence:
  - status: 200
    url: https://api.empowerly.com/health
  - status: 404
    url: https://api.empowerly.com/openapi.json
  - status: 404
    url: https://empowerly.com/developers
  - status: 404
    url: https://empowerly.com/api
  - status: 403
    url: https://empowerly.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/empowerly
  - status: 200
    url: https://status.empowerly.com/api/v2/summary.json
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Empowerly is an education-technology company founded in 2017 by Hanmei Wu and Changxiao Xie that delivers personalized college admissions and career counseling to high-school students. The platform pairs students with a network of more than 100 counselors — including former college admission officers — and layers on data-driven tooling: a proprietary admissions calculator built from thousands of past student outcomes, college-list building, essay editing and review, interview preparation, and startup and research internship placement programs. Students and families work through the Empowerly web portal at app.empowerly.com; counseling packages are sold through an enrollment conversation rather than published price tiers. Empowerly publishes no public developer program, API documentation, or SDKs; the only publicly callable surface on its own domains is the Atlassian-hosted status page API at status.empowerly.com.'
image: https://empowerly.com/empowerly-icon.png
layout: provider
modified: '2026-08-12'
name: Empowerly
nav: Providers
network: true
overview: 'Empowerly is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Status API, Components API, Incidents API, and 1 more. Tagged areas include Company, Education, EdTech, College Admissions, and Counseling.


  The Empowerly catalog on APIs.io includes 1 Spectral governance ruleset.


  Empowerly''s developer surface includes engineering blog, pricing, authentication, and 29 more developer resources.'
plans:
- name: Empowerly Plans Pricing
  plan_count: 0
  slug: empowerly-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Empowerly Rate Limits
  slug: empowerly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Empowerly API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: empowerly-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.75
      facet: regulatory
      mean: 18.4
      score: 36.7
      weight: 0.15
    base: 31.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.5
  coverage:
    artifact_dirs: 30
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.0
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 34.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/empowerly/empowerly-2026-09-02T145352.png
security:
- kind: authentication
  name: Empowerly Authentication
  slug: empowerly-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Empowerly Domain Security
  slug: empowerly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Empowerly Vulnerability Disclosure
  slug: empowerly-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Empowerly Trust Center
  slug: empowerly-trust-center
  summary_line: SOC 2 Type 2
skill_count: 1
skills:
- name: empowerly-check-platform-status
  slug: empowerly-check-platform-status
  url: https://artifacts.apis.io/empowerly/skills/empowerly-check-platform-status.md
slug: empowerly
tags:
- Company
- Education
- EdTech
- College Admissions
- Counseling
- Students
- Career Services
- Consumer Services
- Status Pages
website: https://empowerly.com/
---
