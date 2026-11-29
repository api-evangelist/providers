---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Valimail Agentic Access
  operation_count: 67
  slug: valimail-agentic-access
  summary_line: 67 operations · 34 acting
api_count: 3
apis:
- description: Retrieve email authentication metrics, sender reports, and unidentified sender reports for compliance dashboards and security insights. Documented for customers in the Valimail help center; credential
  name: Valimail Reporting Data API
  slug: valimail-reporting-data-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Accounts API from Valimail — 4 operation(s) for accounts.
  name: Valimail Accounts API
  slug: valimail-accounts-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Authentication API from Valimail — 1 operation(s) for authentication.
  name: Valimail Authentication API
  slug: valimail-authentication-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The DKIMs by Domain API from Valimail — 2 operation(s) for dkims by domain.
  name: Valimail DKIMs by Domain API
  slug: valimail-dkims-by-domain-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The DKIMs by Sender API from Valimail — 2 operation(s) for dkims by sender.
  name: Valimail DKIMs by Sender API
  slug: valimail-dkims-by-sender-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Domains API from Valimail — 2 operation(s) for domains.
  name: Valimail Domains API
  slug: valimail-domains-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The MTA-STS Policy API from Valimail — 2 operation(s) for mta-sts policy.
  name: Valimail MTA-STS Policy API
  slug: valimail-mta-sts-policy-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The MTA-STS Policy Reports API from Valimail — 3 operation(s) for mta-sts policy reports.
  name: Valimail MTA-STS Policy Reports API
  slug: valimail-mta-sts-policy-reports-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Netblocks API from Valimail — 2 operation(s) for netblocks.
  name: Valimail Netblocks API
  slug: valimail-netblocks-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Portfolios API from Valimail — 1 operation(s) for portfolios.
  name: Valimail Portfolios API
  slug: valimail-portfolios-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The SCIM API from Valimail — 2 operation(s) for scim.
  name: Valimail SCIM API
  slug: valimail-scim-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Senders API from Valimail — 3 operation(s) for senders.
  name: Valimail Senders API
  slug: valimail-senders-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The SSO API from Valimail — 1 operation(s) for sso.
  name: Valimail SSO API
  slug: valimail-sso-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The TLS Configuration API from Valimail — 2 operation(s) for tls configuration.
  name: Valimail TLS Configuration API
  slug: valimail-tls-configuration-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Users API from Valimail — 4 operation(s) for users.
  name: Valimail Users API
  slug: valimail-users-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Webhooks API from Valimail — 1 operation(s) for webhooks.
  name: Valimail Webhooks API
  slug: valimail-webhooks-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Senders Reports API from Valimail — 1 operation(s) for senders reports.
  name: Valimail Senders Reports API
  slug: valimail-senders-reports-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Teams API from Valimail — 2 operation(s) for teams.
  name: Valimail Teams API
  slug: valimail-teams-api
artifact_total: 47
asyncapis:
- description: ''
  name: Valimail Webhooks
  slug: valimail-webhooks
collections:
- collection_type: open
  name: Account Management Accounts API
  slug: open-valimail-accounts-api
- collection_type: open
  name: Account Management Accounts Authentication API
  slug: open-valimail-authentication-api
- collection_type: open
  name: Account Management Accounts DKIMs by Domain API
  slug: open-valimail-dkims-by-domain-api
- collection_type: open
  name: Account Management Accounts DKIMs by Sender API
  slug: open-valimail-dkims-by-sender-api
- collection_type: open
  name: Account Management Accounts Domains API
  slug: open-valimail-domains-api
- collection_type: open
  name: Account Management Accounts MTA-STS Policy API
  slug: open-valimail-mta-sts-policy-api
- collection_type: open
  name: Account Management Accounts MTA-STS Policy Reports API
  slug: open-valimail-mta-sts-policy-reports-api
- collection_type: open
  name: Account Management Accounts Netblocks API
  slug: open-valimail-netblocks-api
- collection_type: open
  name: Account Management Accounts Portfolios API
  slug: open-valimail-portfolios-api
- collection_type: open
  name: Account Management Accounts SCIM API
  slug: open-valimail-scim-api
- collection_type: open
  name: Account Management Accounts Senders API
  slug: open-valimail-senders-api
- collection_type: open
  name: Account Management Accounts SSO API
  slug: open-valimail-sso-api
- collection_type: open
  name: Account Management Accounts TLS Configuration API
  slug: open-valimail-tls-configuration-api
- collection_type: open
  name: Account Management Accounts Users API
  slug: open-valimail-users-api
- collection_type: open
  name: Account Management Accounts Webhooks API
  slug: open-valimail-webhooks-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/valimail/overview
- group: other
  href: https://artifacts.apis.io/valimail/capabilities/valimail-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/valimail-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/valimail/overlays/valimail-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/valimail-account-overlay.yaml
- group: other
  href: https://artifacts.apis.io/valimail/overlays/valimail-config-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/valimail-config-overlay.yaml
- group: other
  href: https://artifacts.apis.io/valimail/overlays/valimail-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/valimail-partner-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.valimail.com/
- group: start
  title: ''
  type: Portal
  url: https://app.valimail.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.valimail.com/en/collections/6449843-learn-more-about-our-apis
- group: docs
  title: ''
  type: APIReference
  url: https://api.valimail.com/docs/config.html
- group: start
  title: ''
  type: GettingStarted
  url: https://support.valimail.com/en/articles/10580387-requesting-api-access
- group: operate
  title: ''
  type: Support
  url: https://support.valimail.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.valimail.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ValiMail
- group: commercial
  title: ''
  type: Pricing
  url: https://www.valimail.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.valimail.com/auth/users/sign_in
- group: start
  title: ''
  type: SignUp
  url: https://www.valimail.com/try-monitor-free/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.valimail.com/en/collections/12071845-introduction-to-the-valimail-apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.valimail.com/legal/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.valimail.com/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.valimail.com
- group: operate
  href: https://artifacts.apis.io/valimail/changelog/valimail-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/valimail-changelog.yml
- group: design
  href: https://artifacts.apis.io/valimail/lifecycle/valimail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/valimail-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/valimail/authentication/valimail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valimail-authentication.yml
- group: auth
  title: ''
  type: Security
  url: https://security.valimail.com/
- group: auth
  href: https://artifacts.apis.io/valimail/security/valimail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/valimail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/valimail/security/valimail-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/valimail-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.valimail.com/
- group: auth
  href: https://artifacts.apis.io/valimail/security/valimail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valimail-domain-security.yml
- group: design
  href: https://artifacts.apis.io/valimail/conformance/valimail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valimail-conformance.yml
- group: design
  href: https://artifacts.apis.io/valimail/errors/valimail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/valimail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/valimail/conventions/valimail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/valimail-conventions.yml
- group: start
  href: https://artifacts.apis.io/valimail/sandbox/valimail-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/valimail-sandbox.yml
- group: build
  href: https://artifacts.apis.io/valimail/packages/valimail-packages.yml
  title: ''
  type: Packages
  url: packages/valimail-packages.yml
- group: agent
  href: https://artifacts.apis.io/valimail/mcp/valimail-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/valimail-mcp.yml
- group: agent
  href: https://artifacts.apis.io/valimail/llms/valimail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valimail-llms.txt
- group: commercial
  href: https://artifacts.apis.io/valimail/plans/valimail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valimail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/valimail/rate-limits/valimail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/valimail-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/valimail/asyncapi/valimail-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/valimail-webhooks.yml
- group: design
  href: https://artifacts.apis.io/valimail/data-model/valimail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/valimail-data-model.yml
- group: agent
  href: https://artifacts.apis.io/valimail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/valimail/agentic-access/valimail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/valimail-agentic-access.yml
- group: commercial
  title: ''
  type: APITermsOfUse
  url: https://www.valimail.com/api-terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/valimail/terms/valimail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valimail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valimail/privacy/valimail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valimail-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valimail/eligibility/valimail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valimail-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/valimail/ai-preferences/valimail-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/valimail-ai-preferences.yml
created: '2026-07-17'
description: Valimail is an email authentication platform that automates DMARC enforcement to stop phishing, spoofing, and brand impersonation. Its Monitor, Enforce, Amplify, and Align products give organizations visibility into every service sending on their domains and manage SPF, DKIM, DMARC, BIMI, MTA-STS, and TLS-RPT at scale. Valimail publishes REST APIs — a DMARC Configuration API, a partner Account Management API, and a Reporting Data API — secured with bearer tokens, plus SCIM 2.0 user provisioning and Ed25519-signed webhooks. The platform is FedRAMP LI-SaaS authorized and SOC 2 Type II certified.
finops:
- has_sources: true
  method: derived
  name: Valimail Finops
  primary_unit: ''
  service_category: ''
  slug: valimail-finops
  template: true
image: https://api.valimail.com/images/sites/valimail/favicon_64.png
layout: provider
modified: '2026-08-14'
name: Valimail
nav: Providers
network: true
overview: 'Valimail publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, Authentication API, DKIMs by Domain API, and 15 more. Tagged areas include Email Authentication, DMARC, Email Security, SPF, and DKIM.


  The Valimail catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Valimail''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Valimail Plans Pricing
  plan_count: 5
  slug: valimail-plans-pricing
- name: Valimail Price Estimates
  plan_count: 0
  slug: valimail-price-estimates
random_paper: 15
rate_limits:
- limit_count: 0
  name: Valimail Rate Limits
  slug: valimail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Valimail API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 13
  slug: valimail-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.67
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 63.6
    developer_ergonomics: 67.3
    discoverability: 78.6
    operational_transparency: 50.0
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 64.7
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/valimail/valimail-2026-08-17T082710.png
security:
- kind: authentication
  name: Valimail Authentication
  slug: valimail-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Valimail Domain Security
  slug: valimail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Valimail Vulnerability Disclosure
  slug: valimail-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Valimail Trust Center
  slug: valimail-trust-center
  summary_line: SOC 2 Type II, SOC 3, FedRAMP LI-SaaS
skill_count: 3
skills:
- name: Roll out hosted MTA-STS and TLS-RPT for a domain
  slug: valimail-mta-sts-tls-rpt-rollout
- name: Onboard a domain and manage its DMARC policy
  slug: valimail-onboard-domain-to-dmarc-enforcement
- name: Provision a customer account as a Valimail partner
  slug: valimail-partner-account-provisioning
slug: valimail
tags:
- Email Authentication
- DMARC
- Email Security
- SPF
- DKIM
- BIMI
- MTA-STS
- Anti-Phishing
- Deliverability
- Cybersecurity
website: https://www.valimail.com/
---
