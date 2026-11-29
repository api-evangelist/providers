---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: Ocrolus Agentic Access
  operation_count: 82
  slug: ocrolus-agentic-access
  summary_line: 82 operations · 33 acting · 1 human-in-the-loop
api_count: 14
apis:
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Book Commands API from Ocrolus — 3 operation(s) for book commands.
  name: Ocrolus Book Commands API
  slug: ocrolus-book-commands-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 4
  description: The Book Queries API from Ocrolus — 5 operation(s) for book queries.
  name: Ocrolus Book Queries API
  slug: ocrolus-book-queries-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Business history API from Ocrolus — 4 operation(s) for business history.
  name: Ocrolus Business history API
  slug: ocrolus-business-history-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Business Verification (Deprecated) API from Ocrolus — 3 operation(s) for business verification (deprecated).
  name: Ocrolus Business Verification (Deprecated) API
  slug: ocrolus-business-verification-deprecated-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 4
  description: The Capture API from Ocrolus — 7 operation(s) for capture.
  name: Ocrolus Capture API
  slug: ocrolus-capture-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Cash Flow Analytics API from Ocrolus — 10 operation(s) for cash flow analytics.
  name: Ocrolus Cash Flow Analytics API
  slug: ocrolus-cash-flow-analytics-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Detect API from Ocrolus — 4 operation(s) for detect.
  name: Ocrolus Detect API
  slug: ocrolus-detect-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Encore API from Ocrolus — 5 operation(s) for encore.
  name: Ocrolus Encore API
  slug: ocrolus-encore-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The File Uploads API from Ocrolus — 7 operation(s) for file uploads.
  name: Ocrolus File Uploads API
  slug: ocrolus-file-uploads-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Income API from Ocrolus — 5 operation(s) for income.
  name: Ocrolus Income API
  slug: ocrolus-income-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Legacy Cash Flow Analytics (Deprecated) API from Ocrolus — 4 operation(s) for legacy cash flow analytics (deprecated).
  name: Ocrolus Legacy Cash Flow Analytics (Deprecated) API
  slug: ocrolus-legacy-cash-flow-analytics-deprecated-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Org Level Webhooks API from Ocrolus — 8 operation(s) for org level webhooks.
  name: Ocrolus Org Level Webhooks API
  slug: ocrolus-org-level-webhooks-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Tag Management API from Ocrolus — 4 operation(s) for tag management.
  name: Ocrolus Tag Management API
  slug: ocrolus-tag-management-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 2
  description: The User management API from Ocrolus — 2 operation(s) for user management.
  name: Ocrolus User management API
  slug: ocrolus-user-management-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Webhooks API from Ocrolus — 4 operation(s) for webhooks.
  name: Ocrolus Webhooks API
  slug: ocrolus-webhooks-api
- baseURL: https://auth.ocrolus.com
  baseurl_source: contract
  description: The Oauth API from Ocrolus — 1 operation(s) for oauth.
  name: Ocrolus OAUTH API
  slug: ocrolus-oauth-api
artifact_total: 60
asyncapis:
- description: ''
  name: Ocrolus Webhooks
  slug: ocrolus-webhooks
collections:
- collection_type: postman
  name: Account Level Webhooks Book Commands API
  slug: postman-ocrolus-book-commands-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Book Queries API
  slug: postman-ocrolus-book-queries-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Business history API
  slug: postman-ocrolus-business-history-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Business Verification (Deprecated) API
  slug: postman-ocrolus-business-verification-deprecated-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Capture API
  slug: postman-ocrolus-capture-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Cash Flow Analytics API
  slug: postman-ocrolus-cash-flow-analytics-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Detect API
  slug: postman-ocrolus-detect-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Encore API
  slug: postman-ocrolus-encore-api
- collection_type: postman
  name: Account Level Webhooks Book Commands File Uploads API
  slug: postman-ocrolus-file-uploads-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Income API
  slug: postman-ocrolus-income-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Legacy Cash Flow Analytics (Deprecated) API
  slug: postman-ocrolus-legacy-cash-flow-analytics-deprecated-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Oauth API
  slug: postman-ocrolus-oauth-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Org Level Webhooks API
  slug: postman-ocrolus-org-level-webhooks-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Tag Management API
  slug: postman-ocrolus-tag-management-api
- collection_type: postman
  name: Account Level Webhooks Book Commands User management API
  slug: postman-ocrolus-user-management-api
- collection_type: postman
  name: Account Level Book Commands Webhooks API
  slug: postman-ocrolus-webhooks-api
- collection_type: open
  name: Account Level Webhooks Book Commands API
  slug: open-ocrolus-book-commands-api
- collection_type: open
  name: Account Level Webhooks Book Commands Book Queries API
  slug: open-ocrolus-book-queries-api
- collection_type: open
  name: Account Level Webhooks Book Commands Business history API
  slug: open-ocrolus-business-history-api
- collection_type: open
  name: Account Level Webhooks Book Commands Business Verification (Deprecated) API
  slug: open-ocrolus-business-verification-deprecated-api
- collection_type: open
  name: Account Level Webhooks Book Commands Capture API
  slug: open-ocrolus-capture-api
- collection_type: open
  name: Account Level Webhooks Book Commands Cash Flow Analytics API
  slug: open-ocrolus-cash-flow-analytics-api
- collection_type: open
  name: Account Level Webhooks Book Commands Detect API
  slug: open-ocrolus-detect-api
- collection_type: open
  name: Account Level Webhooks Book Commands Encore API
  slug: open-ocrolus-encore-api
- collection_type: open
  name: Account Level Webhooks Book Commands File Uploads API
  slug: open-ocrolus-file-uploads-api
- collection_type: open
  name: Account Level Webhooks Book Commands Income API
  slug: open-ocrolus-income-api
- collection_type: open
  name: Account Level Webhooks Book Commands Legacy Cash Flow Analytics (Deprecated) API
  slug: open-ocrolus-legacy-cash-flow-analytics-deprecated-api
- collection_type: open
  name: Account Level Webhooks Book Commands Oauth API
  slug: open-ocrolus-oauth-api
- collection_type: open
  name: Account Level Webhooks Book Commands Org Level Webhooks API
  slug: open-ocrolus-org-level-webhooks-api
- collection_type: open
  name: Account Level Webhooks Book Commands Tag Management API
  slug: open-ocrolus-tag-management-api
- collection_type: open
  name: Account Level Webhooks Book Commands User management API
  slug: open-ocrolus-user-management-api
- collection_type: open
  name: Account Level Book Commands Webhooks API
  slug: open-ocrolus-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/ocrolus/rate-limits/ocrolus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ocrolus-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ocrolus.com/feed/
- group: other
  href: https://artifacts.apis.io/ocrolus/capabilities/ocrolus-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ocrolus-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ocrolus/overview
- group: company
  title: ''
  type: Website
  url: https://ocrolus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ocrolus.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ocrolus.com/docs/guide
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ocrolus.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ocrolus.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/ocrolus/authentication/ocrolus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ocrolus-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ocrolus.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.ocrolus.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ocrolus
- group: start
  title: ''
  type: SignUp
  url: https://app.ocrolus.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.ocrolus.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.ocrolus.com/legal/terms-of-use-88ee7151
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.ocrolus.com/legal/privacy-policy-958a2463
- group: build
  title: ''
  type: Postman
  url: https://docs.ocrolus.com/docs/using-ocrolus-with-postman
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ocrolus.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ocrolus.com/changelog
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.ocrolus.com/docs/breaking-change-policy
- group: design
  href: https://artifacts.apis.io/ocrolus/lifecycle/ocrolus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ocrolus-lifecycle.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.ocrolus.com/
- group: auth
  href: https://artifacts.apis.io/ocrolus/security/ocrolus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ocrolus-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://security.ocrolus.com/
- group: auth
  href: https://artifacts.apis.io/ocrolus/security/ocrolus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ocrolus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ocrolus/security/ocrolus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocrolus-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ocrolus/conformance/ocrolus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ocrolus-conformance.yml
- group: design
  href: https://artifacts.apis.io/ocrolus/conventions/ocrolus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ocrolus-conventions.yml
- group: design
  href: https://artifacts.apis.io/ocrolus/data-model/ocrolus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ocrolus-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ocrolus/agentic-access/ocrolus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ocrolus-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/ocrolus/mcp/ocrolus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ocrolus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ocrolus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ocrolus/llms/ocrolus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ocrolus-llms.txt
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-account-level-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-account-level-webhooks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-analyze-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-analyze-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-book-commands-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-book-commands-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-book-queries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-book-queries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-business-history-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-business-history-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-capture-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-capture-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-detect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-detect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-encore-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-encore-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-file-uploads-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-file-uploads-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-income-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-income-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-org-level-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-org-level-webhooks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-tag-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-tag-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-user-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-user-management-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/ocrolus/terms/ocrolus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ocrolus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ocrolus/privacy/ocrolus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ocrolus-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/ocrolus/deprecation/ocrolus-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/ocrolus-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/ocrolus/eligibility/ocrolus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ocrolus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ocrolus/ai-preferences/ocrolus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ocrolus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ocrolus/data-license/ocrolus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ocrolus-data-license.yml
created: '2026-07-17'
description: 'Ocrolus is a fintech document-automation and analytics platform that helps lenders analyze financial documents - bank statements, pay stubs, tax forms and more - with high accuracy. Its API covers Classify, Capture, Detect and Analyze: document classification and data extraction, fraud and authenticity detection, cash-flow analytics, income calculation for mortgage and SMB/consumer lending, business verification, tag management and webhooks. Authentication is OAuth 2.0 client credentials issuing JWT access tokens, over a REST API at api.ocrolus.com.'
image: https://www.ocrolus.com/wp-content/uploads/2025/10/social-home-page.jpg
layout: provider
modified: '2026-10-06'
name: Ocrolus
nav: Providers
network: true
overview: 'Ocrolus publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Book Commands API, Book Queries API, Business history API, and 13 more. Tagged areas include Company, Fintech, Document Automation, Lending, and Underwriting.


  The Ocrolus catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ocrolus'' developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 47 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 1
  name: Ocrolus Rate Limits
  slug: ocrolus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Ocrolus API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 14
  slug: ocrolus-rules
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 16.6
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.37
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 56.1
    developer_ergonomics: 63.7
    discoverability: 78.6
    operational_transparency: 81.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: glba
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ocrolus/ocrolus-2026-08-07T185929.png
security:
- kind: authentication
  name: Ocrolus Authentication
  slug: ocrolus-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ocrolus Domain Security
  slug: ocrolus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ocrolus Vulnerability Disclosure
  slug: ocrolus-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Ocrolus Trust Center
  slug: ocrolus-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR, CSA STAR
skill_count: 4
skills:
- name: Analyze a bank statement with Ocrolus
  slug: ocrolus-analyze-bank-statement
- name: Configure Ocrolus webhooks for async completion
  slug: ocrolus-configure-webhooks
- name: Detect document fraud signals with Ocrolus
  slug: ocrolus-detect-fraud
- name: Calculate income for mortgage underwriting with Ocrolus
  slug: ocrolus-mortgage-income
slug: ocrolus
tags:
- Company
- Fintech
- Document Automation
- Lending
- Underwriting
- OCR
- Fraud Prevention
- Income Verification
- Bank Statement Analysis
- Mortgage
- Machine Learning
- Cash Flow Analytics
website: https://ocrolus.com
---
