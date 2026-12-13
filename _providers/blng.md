---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - https://blng.ai/pricing
  - https://billing.blng.ai/billing/products
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 58
  human_in_the_loop: 3
  name: Blng Agentic Access
  operation_count: 101
  slug: blng-agentic-access
  summary_line: 101 operations · 58 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://users.blng.ai
  baseurl_source: declared
  description: REST API that manages BLNG users, roles and permissions, workspaces and workspace members, workspace and subscription invitations, organizations, SSO configuration, marketing consent, tooltips, and us
  name: BLNG User API
  slug: blng-user-api
- baseURL: https://billing.blng.ai
  baseurl_source: declared
  description: REST API that manages BLNG payment and billing — listing Stripe products and prices, creating Stripe checkout sessions and customer-portal sessions, confirming checkout, and submitting enterprise "con
  name: BLNG Billing API
  slug: blng-billing-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Chat Prompts API from Blng — 2 operation(s) for chat prompts.
  name: Blng Chat Prompts API
  slug: blng-chat-prompts-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Composite API from Blng — 2 operation(s) for composite.
  name: Blng Composite API
  slug: blng-composite-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Design Journey API from Blng — 16 operation(s) for design journey.
  name: Blng Design Journey API
  slug: blng-design-journey-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Invitation API from Blng — 5 operation(s) for invitation.
  name: Blng Invitation API
  slug: blng-invitation-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Journeys API from Blng — 6 operation(s) for journeys.
  name: Blng Journeys API
  slug: blng-journeys-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Organization API from Blng — 3 operation(s) for organization.
  name: Blng Organization API
  slug: blng-organization-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Prompts API from Blng — 4 operation(s) for prompts.
  name: Blng Prompts API
  slug: blng-prompts-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Subscription API from Blng — 4 operation(s) for subscription.
  name: Blng Subscription API
  slug: blng-subscription-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The User Subscription API from Blng — 3 operation(s) for user subscription.
  name: Blng User Subscription API
  slug: blng-user-subscription-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The User Tooltip API from Blng — 2 operation(s) for user tooltip.
  name: Blng User Tooltip API
  slug: blng-user-tooltip-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Webhook API from Blng — 3 operation(s) for webhook.
  name: Blng Webhook API
  slug: blng-webhook-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Workspace API from Blng — 15 operation(s) for workspace.
  name: Blng Workspace API
  slug: blng-workspace-api
- baseURL: https://users.blng.ai
  baseurl_source: declared
  description: The User Library API from Blng — 2 operation(s) for user library.
  name: Blng User Library API
  slug: blng-user-library-api
- baseURL: https://users.blng.ai
  baseurl_source: declared
  description: The User Settings API from Blng — 1 operation(s) for user settings.
  name: Blng User Settings API
  slug: blng-user-settings-api
artifact_total: 30
asyncapis:
- description: ''
  name: Blng Webhooks
  slug: blng-webhooks
common:
- group: other
  href: https://artifacts.apis.io/blng/capabilities/blng-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/blng-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/blng/overlays/blng-journey-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blng-journey-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/blng/agentic-access/blng-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blng-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blng/security/blng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blng-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blng.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blng.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blng.ai/getting-started/
- group: operate
  title: ''
  type: HelpCenter
  url: https://portal.blng.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://blng.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/blng/plans/blng-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blng-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://blng.ai/news
- group: operate
  title: ''
  type: Support
  url: mailto:support@blng.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.blng.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blng.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blng.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blng-ai/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/blng.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blng-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blng.ai/
- group: design
  href: https://artifacts.apis.io/blng/lifecycle/blng-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blng-lifecycle.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.blng.ai/
- group: auth
  href: https://artifacts.apis.io/blng/security/blng-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blng-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blng/authentication/blng-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blng-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blng/scopes/blng-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blng-scopes.yml
- group: design
  href: https://artifacts.apis.io/blng/conventions/blng-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blng-conventions.yml
- group: design
  href: https://artifacts.apis.io/blng/errors/blng-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blng-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blng/data-model/blng-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blng-data-model.yml
- group: design
  href: https://artifacts.apis.io/blng/conformance/blng-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blng-conformance.yml
- group: operate
  href: https://artifacts.apis.io/blng/rate-limits/blng-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blng-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/blng/llms/blng-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blng-llms.txt
- group: agent
  href: https://artifacts.apis.io/blng/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/blng/terms/blng-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blng-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blng/privacy/blng-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blng-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blng/compliance/blng-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blng-compliance.yml
- group: other
  href: https://artifacts.apis.io/blng/eligibility/blng-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blng-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blng/ai-preferences/blng-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blng-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blng/data-license/blng-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blng-data-license.yml
created: '2026-07-17'
description: BLNG is an AI-driven creative suite for the jewelry industry, giving jewelers, designers, brands, and retailers tools to explore, refine, and present designs fast and without compromise. Its Design product turns sketches, doodles, photos, illustrations, or text prompts into photorealistic renderings on web and iOS; Studio transforms CAD models into market-ready marketing photos and videos at scale; and Retail enables live, made-to-order design in-store. BLNG is a Speedinvest portfolio company. BLNG publishes no developer program, but the web application is backed by three first-party REST APIs whose OpenAPI definitions are served publicly and unauthenticated behind Swagger UI on its own hosts — a Journey API for design journeys, prompts, image assets and 3D model generation, a User API for users, workspaces, invitations, organizations and subscriptions, and a Billing API for Stripe-backed products, checkout and subscription webhooks. All three authenticate with AWS Cognito bearer
  tokens issued at auth.app.blng.ai.
finops:
- has_sources: true
  method: derived
  name: Blng Finops
  primary_unit: user
  service_category: ''
  slug: blng-finops
  template: false
image: https://cdn.sanity.io/images/4x3qe5zn/production/5354c7992cf9027bbe7400e2c4079f2c46e40cd8-4800x2520.png?w=1200&h=630
layout: provider
modified: '2026-08-13'
name: Blng
nav: Providers
network: true
overview: 'Blng publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including User API, Billing API, Chat Prompts API, and 13 more. Tagged areas include Company, Jewelry, Generative AI, Design, and Creative Tools.


  The Blng catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Blng''s developer surface includes documentation, getting-started guide, pricing, engineering blog, support, signup flow, authentication, and 30 more developer resources.'
plans:
- name: Blng Plans Pricing
  plan_count: 5
  slug: blng-plans-pricing
- name: Blng Price Estimates
  plan_count: 0
  slug: blng-price-estimates
random_paper: 27
rate_limits:
- limit_count: 2
  name: Blng Rate Limits
  slug: blng-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Blng API Rules
  rule_count: 54
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 11
  slug: blng-rules
scopes:
- name: Blng Scopes
  scope_count: 4
  slug: blng-scopes
  summary_line: 4 scopes · implicit
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 17.9
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.81
  coverage:
    artifact_dirs: 39
    catalog_earned: 61.5
    catalog_earned_first_party: 12.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 52.6
    developer_ergonomics: 48.3
    discoverability: 71.4
    operational_transparency: 28.6
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 62.5
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/blng/blng-2026-07-25T203330.png
security:
- kind: authentication
  name: Blng Authentication
  slug: blng-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Blng Domain Security
  slug: blng-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Blng Trust Center
  slug: blng-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: blng-generate-a-3d-model
  slug: blng-generate-a-3d-model
- name: blng-manage-workspace-membership
  slug: blng-manage-workspace-membership
- name: blng-run-a-design-journey
  slug: blng-run-a-design-journey
slug: blng
tags:
- Company
- Jewelry
- Generative AI
- Design
- Creative Tools
- Rendering
- Marketing
- Retail
- 3D Models
- Image Generation
- Workspace
- Billing
- OpenAPI
- AWS Cognito
website: https://blng.ai
---
