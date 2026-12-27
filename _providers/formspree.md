---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Formspree Agentic Access
  operation_count: 1
  slug: formspree-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'Public POST endpoint per form. Accepts standard HTML form posts and cross-origin AJAX (Accept: application/json) and returns JSON. No auth for the submission itself; per-form spam controls.'
  name: Formspree Form Submission Endpoint
  slug: submission
- description: REST API for retrieving submissions and managing forms. Endpoints under /api/0/forms/<hashid>/. Bearer auth using a public read-only API key or a Master API key (paid plans only). Supports since/limit
  name: Formspree Forms API
  slug: forms-api
- baseURL: https://formspree.io/f/<hashid>
  baseurl_source: declared
  description: The Forms API from Formspree — 1 operation(s) for forms.
  name: Formspree Forms API
  phrasing_intents:
  - id: listFormSubmissions
    intent: List a form's submissions
    question: How do I see all the responses a user sent to my form?
  phrasing_ops: 1
  slug: formspree-forms-api
artifact_total: 14
collections:
- collection_type: open
  name: Formspree Form Submissions Forms API
  slug: open-formspree-forms-api
- collection_type: open
  name: Formspree Form Submissions API
  slug: open-formspree
common:
- group: company
  title: ''
  type: Blog
  url: https://formspree.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://formspree.io/blog/index.xml
- group: agent
  href: https://artifacts.apis.io/formspree/agentic-access/formspree-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formspree-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/formspree/security/formspree-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/formspree-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/formspree/security/formspree-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formspree-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formspree/security/formspree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formspree-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/formspree/authentication/formspree-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formspree-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/formspree
- group: company
  title: ''
  type: Website
  url: https://formspree.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.formspree.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://formspree.io/plans
- group: build
  title: ''
  type: GitHub
  url: https://github.com/formspree
- group: operate
  title: ''
  type: StatusPage
  url: https://www.formspreestatus.com/
- group: commercial
  href: https://artifacts.apis.io/formspree/plans/formspree-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formspree-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/formspree/rate-limits/formspree-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/formspree-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/formspree/finops/formspree-finops.yml
  title: ''
  type: FinOps
  url: finops/formspree-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://formspree.io/llms.txt
- group: other
  href: https://artifacts.apis.io/formspree/compliance/formspree-compliance.yml
  title: ''
  type: Attestations
  url: compliance/formspree-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://formspree.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://formspree.io/.well-known/skills/index.json
created: '2026-05-08'
description: 'Formspree is a form backend for static and Jamstack sites. Two API surfaces matter: (1) the public form-submission endpoint (formspree.io/f/{hashid}) that accepts POST submissions and returns JSON when the Accept header is set, and (2) the Forms API (formspree.io/api/0/...) for programmatic submission retrieval, export and form management. Plugins and the Formspree CLI extend the surface.'
finops:
- has_sources: true
  method: generated
  name: Formspree Finops
  primary_unit: plan-month
  service_category: Forms / Backend
  slug: formspree-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/formspree.png
layout: provider
modified: '2026-10-06'
name: Formspree
nav: Providers
network: true
overview: 'Formspree publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Forms API, and 2 more. Tagged areas include Forms, Backend, Static Sites, Email, and Webhook.


  The Formspree catalog on APIs.io includes 1 Spectral governance ruleset.


  Formspree''s developer surface includes engineering blog, authentication, documentation, pricing, GitHub presence, and 15 more developer resources.'
plans:
- name: Formspree Plans Pricing
  plan_count: 4
  slug: formspree-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Formspree Rate Limits
  slug: formspree-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Formspree API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: formspree-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 39.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.22
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/formspree/formspree-2026-06-20T181435.png
security:
- kind: authentication
  name: Formspree Authentication
  slug: formspree-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Formspree Domain Security
  slug: formspree-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Formspree Vulnerability Disclosure
  slug: formspree-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Formspree Trust Center
  slug: formspree-trust-center
  summary_line: SOC 2, GDPR
slug: formspree
tags:
- Forms
- Backend
- Static Sites
- Email
- Webhook
- JAMstack
- CLI
website: https://formspree.io/
---
