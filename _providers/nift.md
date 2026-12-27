---
access_model:
  confidence: high
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans/nift-plans-pricing.yml
  - https://github.com/nift-sdks/nift-flow-sdk-docs/blob/main/docs/sdk/customer-status-server.md
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: NIFT Agentic Access
  operation_count: 2
  slug: nift-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.gonift.com
  baseurl_source: spec
  description: Customer status and deletion operations for partners.
  name: NIFT Customers API
  slug: nift-customers-api
artifact_total: 13
collections:
- collection_type: open
  name: Nift Partners Customers API
  slug: open-nift-customers-api
common:
- group: other
  href: https://artifacts.apis.io/nift/overlays/nift-partners-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nift-partners-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.gonift.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/nift-sdks/nift-flow-sdk-docs
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/nift-sdks/nift-flow-sdk-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/nift-sdks/nift-flow-sdk-docs/blob/main/docs/sdk/web.md#quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nift-sdks
- group: operate
  title: ''
  type: Support
  url: https://www.gonift.com/contact_us/
- group: company
  title: ''
  type: Blog
  url: https://www.gonift.com/business/newsroom/
- group: start
  title: ''
  type: SignUp
  url: https://www.gonift.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gonift.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gonift.com/privacy/
- group: auth
  href: https://artifacts.apis.io/nift/authentication/nift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nift-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nift/scopes/nift-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nift-scopes.yml
- group: build
  href: https://artifacts.apis.io/nift/packages/nift-packages.yml
  title: ''
  type: SDKs
  url: packages/nift-packages.yml
- group: build
  href: https://artifacts.apis.io/nift/packages/nift-packages.yml
  title: ''
  type: Packages
  url: packages/nift-packages.yml
- group: design
  href: https://artifacts.apis.io/nift/components/nift-components.yml
  title: ''
  type: Components
  url: components/nift-components.yml
- group: agent
  href: https://artifacts.apis.io/nift/mcp/nift-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nift-mcp.yml
- group: build
  href: https://artifacts.apis.io/nift/mcp/nift-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nift-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nift/agentic-access/nift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nift-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/nift/llms/nift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nift-llms.txt
- group: design
  href: https://artifacts.apis.io/nift/conventions/nift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nift-conventions.yml
- group: design
  href: https://artifacts.apis.io/nift/conventions/nift-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nift-conventions.yml
- group: design
  href: https://artifacts.apis.io/nift/errors/nift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nift/lifecycle/nift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nift-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nift/conformance/nift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nift-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nift/conformance/nift-conformance.yml
  title: ''
  type: Compliance
  url: conformance/nift-conformance.yml
- group: design
  href: https://artifacts.apis.io/nift/data-model/nift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nift-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nift/security/nift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nift/security/nift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nift-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gonift.com/business/vulnerability-disclosure-policy
- group: commercial
  href: https://artifacts.apis.io/nift/plans/nift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nift-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nift/rate-limits/nift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nift/terms/nift-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nift-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nift/privacy/nift-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nift-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nift/eligibility/nift-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nift-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nift/ai-preferences/nift-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nift-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nift/data-license/nift-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nift-data-license.yml
created: '2026-07-17'
description: 'Nift is a customer-gifting and acquisition platform: businesses send "thank-you" gifts that let their own customers discover and try new brands, restaurants, and services, while the partnering brands gain new customers at the moment of gift selection. Proprietary AI matches each recipient to relevant gift options. For developers, Nift ships a partner integration surface: first-party SDKs (Web, iOS, Android, React Native) that embed the Nift gift-redemption "card flow" directly into a partner''s app, plus a server-side Partners API secured with OAuth 2.0 client credentials for looking up customer eligibility status and submitting GDPR-style customer deletion (anonymization) requests. Backed by Foundry Group.'
finops:
- has_sources: true
  method: derived
  name: NIFT Finops
  primary_unit: ''
  service_category: ''
  slug: nift-finops
  template: true
image: https://cdn.nift.me/assets/media_library/Nift-30-GiftCard-330af8982cf61d121b763521121a4025dd0f85b6010e361ebc736d0fa0d13d78.png
layout: provider
modified: '2026-08-13'
name: NIFT
nav: Providers
network: true
overview: 'NIFT publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Customers API. Tagged areas include Company, Marketing, Gifting, Customer Acquisition, and Loyalty.


  The NIFT catalog on APIs.io includes 1 Spectral governance ruleset.


  NIFT''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, authentication, and 32 more developer resources.'
plans:
- name: NIFT Plans Pricing
  plan_count: 0
  slug: nift-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: NIFT Rate Limits
  slug: nift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: NIFT API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: nift-rules
scopes:
- name: NIFT Scopes
  scope_count: 2
  slug: nift-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.92
  coverage:
    artifact_dirs: 37
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 16.9
    developer_ergonomics: 64.5
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nift/nift-2026-08-07T185254.png
security:
- kind: authentication
  name: NIFT Authentication
  slug: nift-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: NIFT Domain Security
  slug: nift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NIFT Vulnerability Disclosure
  slug: nift-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: Check Nift customer status
  slug: nift-check-customer-status
  url: https://artifacts.apis.io/nift/skills/nift-check-customer-status.md
- name: Submit Nift customer deletion requests
  slug: nift-delete-customers
  url: https://artifacts.apis.io/nift/skills/nift-delete-customers.md
slug: nift
tags:
- Company
- Marketing
- Gifting
- Customer Acquisition
- Loyalty
- Rewards
- SDK
- Partners
website: https://www.gonift.com
---
