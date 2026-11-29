---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/auditboard/hosts/auditboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auditboard-hosts.yml
- group: build
  href: https://artifacts.apis.io/auditboard/integrations/auditboard-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/auditboard-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/auditboard/vendors/auditboard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auditboard-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://optro.ai/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/optro
- group: auth
  href: https://artifacts.apis.io/auditboard/security/auditboard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/auditboard-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://optro.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.auditboard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.auditboard.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.auditboard.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.auditboard.com/docs/getting-started-1
- group: company
  title: ''
  type: Blog
  url: https://optro.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://optro.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://login.auditboardapp.com/
- group: start
  title: ''
  type: Login
  url: https://login.auditboardapp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://optro.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optro.ai/privacy-notice
- group: operate
  title: ''
  type: Support
  url: https://support.soxhub.com/hc/en-us
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.optro.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.optro.ai/
- group: auth
  href: https://artifacts.apis.io/auditboard/security/auditboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auditboard-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/auditboard/llms/auditboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auditboard-llms.txt
- group: other
  href: https://artifacts.apis.io/auditboard/privacy/auditboard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auditboard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auditboard/compliance/auditboard-compliance.yml
  title: ''
  type: Attestations
  url: compliance/auditboard-compliance.yml
coverage:
  checked: '2026-10-20'
  detail: developer.auditboard.com (ReadMe portal), including /openapi.json and /llms.txt, redirects every request to an Azure AD SAML login at login.microsoftonline.com, so the API reference is visible only to signed-in Optro customers.
  evidence:
  - status: 302
    url: https://developer.auditboard.com/
  - status: 302
    url: https://developer.auditboard.com/openapi.json
  - status: 200
    url: https://optro.ai/pricing
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: AuditBoard (rebranded in 2026 as Optro) is an AI-powered GRC (governance, risk, and compliance) SaaS platform used by more than half of the Fortune 500 to run their audit, risk, and compliance programs. Its connected-risk suite spans Controls Management (SOX), OpsAudit (operational/internal audit), RiskOversight (enterprise/operational risk), CrossComply (IT risk and cybersecurity compliance), ESG, RegComply (regulatory compliance), and AI Governance. Optro exposes a developer platform at developer.auditboard.com (a login-gated ReadMe portal) for programmatic access, plus documented integrations with systems such as ServiceNow, Workiva, and Microsoft 365. AuditBoard was surfaced as a Battery Ventures portfolio company and enriched here from its public web surface; the API reference itself sits behind an end-user login, so no public OpenAPI is captured.
image: https://cdn.sanity.io/images/rmkwjgaf/production-churro/4dc2ef110eb5013e1f3a6ba590de3fdc26471fe1-1200x630.jpg
layout: provider
modified: '2026-07-18'
name: AuditBoard
nav: Providers
network: true
overview: 'AuditBoard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GRC, Governance Risk Compliance, Audit Management, and Risk Management.


  AuditBoard''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 17 more developer resources.'
plans:
- name: AuditBoard Plans Pricing
  plan_count: 0
  slug: auditboard-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 21.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 40.5
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auditboard/auditboard-2026-07-25T201657.png
security:
- kind: domain-security
  name: AuditBoard Domain Security
  slug: auditboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AuditBoard Trust Center
  slug: auditboard-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR, CSA STAR
slug: auditboard
tags:
- Company
- GRC
- Governance Risk Compliance
- Audit Management
- Risk Management
- Compliance
- Internal Audit
- SOX
- Cybersecurity Compliance
- ESG
- AI Governance
- Software-as-a-Service
- Artificial Intelligence
- Enterprise
website: https://optro.ai/
---
