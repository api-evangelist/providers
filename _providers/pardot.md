---
access_model:
  confidence: high
  label: Sales-assisted, with published list pricing
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans/pardot-plans-pricing.yml
  - https://www.salesforce.com/marketing/b2b-automation/pricing/
  trial: true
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
    delegated_identity: documented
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Salesforce Marketing Cloud Account Engagement (Pardot) Agentic Access
  operation_count: 35
  slug: pardot-agentic-access
  summary_line: 35 operations · 11 acting
api_count: 1
apis:
- description: Version 5 REST API for managing prospects, accounts, campaigns, emails, forms, lists, and engagement programs in Marketing Cloud Account Engagement. Authentication uses Salesforce OAuth 2.0 with the p
  name: Account Engagement API v5
  slug: account-engagement-api-v5
- description: Legacy v3/v4 REST API endpoints for Pardot resources. Still supported for many objects not yet migrated to v5; uses the same Salesforce OAuth 2.0 authentication scheme.
  name: Account Engagement API v3/v4 (Legacy)
  slug: account-engagement-api-v4
- baseURL: https://pi.pardot.com/api/v5
  baseurl_source: declared
  description: The Objects API from Salesforce Marketing Cloud Account Engagement (Pardot) — 24 operation(s) for objects.
  name: Salesforce Marketing Cloud Account Engagement (Pardot) Objects API
  phrasing_intents:
  - id: getObjectsProspects
    intent: Query prospects
    question: How do I find prospects matching a field value?
  - id: postObjectsProspects
    intent: Create a prospect
    question: How do I add a new prospect?
  - id: getObjectsProspectsById
    intent: Read a prospect
    question: How do I look up one prospect's details?
  - id: patchObjectsProspectsById
    intent: Update a prospect
    question: How do I change a prospect's company or job title?
  - id: deleteObjectsProspectsById
    intent: Delete a prospect
    question: How do I remove a prospect?
  - id: getObjectsCampaigns
    intent: Query campaigns
    question: How do I find campaigns?
  - id: postObjectsCampaigns
    intent: Create a campaign
    question: How do I create a new campaign?
  - id: getObjectsCampaignsById
    intent: Read a campaign
    question: How do I look up one campaign's details?
  phrasing_ops: 35
  slug: pardot-objects-api
artifact_total: 20
collections:
- collection_type: open
  name: Salesforce Account Engagement (Pardot) API v5 Objects API
  slug: open-pardot-objects-api
- collection_type: open
  name: Salesforce Account Engagement (Pardot) API v5
  slug: open-pardot
common:
- group: commercial
  href: https://artifacts.apis.io/pardot/finops/pardot-finops.yml
  title: ''
  type: FinOps
  url: finops/pardot-finops.yml
- group: design
  href: https://artifacts.apis.io/pardot/rules/pardot-rules.yml
  title: ''
  type: Spectral
  url: rules/pardot-rules.yml
- group: design
  href: https://artifacts.apis.io/pardot/vocabulary/pardot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pardot-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/pardot/hosts/pardot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pardot-hosts.yml
- group: build
  href: https://artifacts.apis.io/pardot/integrations/pardot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pardot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pardot/vendors/pardot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pardot-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesforce.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.salesforce.com/company/leadership/
- group: other
  href: https://artifacts.apis.io/pardot/capabilities/pardot-capability-edges.yml
  title: Salesforce Marketing Cloud Account Engagement (Pardot) Business Capability Map
  type: CapabilityMap
  url: capabilities/pardot-capability-edges.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: agent
  href: https://artifacts.apis.io/pardot/agentic-access/pardot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pardot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pardot/security/pardot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pardot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pardot/security/pardot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pardot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pardot/authentication/pardot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pardot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pardot/scopes/pardot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pardot-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pardot
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/marketing/b2b-automation/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.salesforce.com/docs/marketing/pardot/guide/overview.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/marketing/b2b-automation/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.salesforce.com/form/signup/freetrial-b2bma/
- group: auth
  href: https://artifacts.apis.io/pardot/security/pardot-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pardot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pardot/security/pardot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pardot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pardot/security/pardot-trust-center.yml
  title: ''
  type: Compliance
  url: security/pardot-trust-center.yml
- group: design
  href: https://artifacts.apis.io/pardot/conformance/pardot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pardot-conformance.yml
- group: design
  href: https://artifacts.apis.io/pardot/conventions/pardot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pardot-conventions.yml
- group: design
  href: https://artifacts.apis.io/pardot/errors/pardot-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pardot-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pardot/lifecycle/pardot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pardot-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.salesforce.com/docs/marketing/pardot/guide/transitioning-v5.html
- group: operate
  href: https://artifacts.apis.io/pardot/rate-limits/pardot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pardot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pardot/plans/pardot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pardot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pardot/data-model/pardot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pardot-data-model.yml
- group: build
  href: https://artifacts.apis.io/pardot/packages/pardot-packages.yml
  title: ''
  type: Packages
  url: packages/pardot-packages.yml
- group: build
  href: https://artifacts.apis.io/pardot/packages/pardot-packages.yml
  title: ''
  type: SDKs
  url: packages/pardot-packages.yml
- group: start
  href: https://artifacts.apis.io/pardot/sandbox/pardot-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pardot-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pardot/components/pardot-components.yml
  title: ''
  type: Components
  url: components/pardot-components.yml
- group: agent
  href: https://artifacts.apis.io/pardot/mcp/pardot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pardot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pardot/llms/pardot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pardot-llms.txt
- group: agent
  href: https://artifacts.apis.io/pardot/well-known/pardot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pardot-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pardot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/pardot/schemas/pardot-schemas.yml
  title: ''
  type: XMLSchema
  url: schemas/pardot-schemas.yml
- group: build
  title: ''
  type: Postman
  url: https://github.com/pardot/postman-pardot-apis
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.salesforce.com/docs/marketing/pardot/guide/overview.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.salesforce.com/docs/marketing/pardot/guide/version5overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.salesforce.com/docs/marketing/pardot/guide/getting-started.html
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/s/articleView?id=sf.bundle_pardot_parent.htm&type=5
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/sfdc-website-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/pardot/api-schemas
- group: commercial
  href: https://artifacts.apis.io/pardot/terms/pardot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pardot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pardot/privacy/pardot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pardot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pardot/eligibility/pardot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pardot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pardot/data-license/pardot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pardot-data-license.yml
created: '2026-05-11'
description: Salesforce Marketing Cloud Account Engagement, formerly known as Pardot, is a B2B marketing automation platform tightly integrated with Salesforce CRM for lead generation, lead nurturing, email marketing, and marketing ROI reporting. The platform provides campaigns, forms, landing pages, dynamic content, lead scoring/grading, and Engagement Studio for multi-step nurture programs. Version 5 of the Account Engagement REST API uses Salesforce OAuth 2.0 authentication and requires a Business Unit ID header, with hosts at pi.pardot.com (production) and pi.demo.pardot.com (sandbox).
finops:
- has_sources: true
  method: derived
  name: Salesforce Marketing Cloud Account Engagement (Pardot) Finops
  primary_unit: org
  service_category: ''
  slug: pardot-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pardot.png
layout: provider
modified: '2026-08-21'
name: Salesforce Marketing Cloud Account Engagement (Pardot)
nav: Providers
network: true
overview: 'Salesforce Marketing Cloud Account Engagement (Pardot) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Objects API, and 2 more. Tagged areas include Marketing Automation, B2B Marketing, Lead Generation, Email Marketing, and Salesforce.


  The Salesforce Marketing Cloud Account Engagement (Pardot) catalog on APIs.io includes 1 Spectral governance ruleset.


  Salesforce Marketing Cloud Account Engagement (Pardot)''s developer surface includes authentication, documentation, pricing, signup flow, sandbox, API reference, getting-started guide, and 47 more developer resources.'
plans:
- name: Salesforce Marketing Cloud Account Engagement (Pardot) Plans Pricing
  plan_count: 11
  slug: pardot-plans-pricing
- name: Salesforce Marketing Cloud Account Engagement (Pardot) Price Estimates
  plan_count: 0
  slug: pardot-price-estimates
random_paper: 10
rate_limits:
- limit_count: 5
  name: Salesforce Marketing Cloud Account Engagement (Pardot) Rate Limits
  slug: pardot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Salesforce Marketing Cloud Account Engagement (Pardot) API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: pardot-rules
scopes:
- name: Salesforce Marketing Cloud Account Engagement (Pardot) Scopes
  scope_count: 1
  slug: pardot-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 61.7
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
    base: 57.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.75
  coverage:
    artifact_dirs: 45
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 18.0
    developer_ergonomics: 76.2
    discoverability: 76.8
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.7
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
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/pardot/pardot-2026-06-20T191406.png
security:
- kind: authentication
  name: Salesforce Marketing Cloud Account Engagement (Pardot) Authentication
  slug: pardot-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Salesforce Marketing Cloud Account Engagement (Pardot) Domain Security
  slug: pardot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Salesforce Marketing Cloud Account Engagement (Pardot) Vulnerability Disclosure
  slug: pardot-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Salesforce Marketing Cloud Account Engagement (Pardot) Trust Center
  slug: pardot-trust-center
  summary_line: C5 (ISAE 3000), CCCS Assessment - Protected B, CJIS, CSA STAR, DoD IL2, DoD IL4, DoD IL5, EU Cloud Code of Conduct, FedRAMP High, FedRAMP Moderate, GDPR, HIPAA, HITRUST, IRAP, ISMAP, ISO 22301, ISO 27001, ISO 27017, ISO 27018, ISO 42001, ISO 9001, NEN 7510, NIST SP 800-171, PCI DSS, PrivacyMark, SOC 1, SOC 2, SOC 3, Salesforce BCRs, TISAX, TX-RAMP, U.S. Data Privacy Framework (DPF), WCAG 2.2 AA
skill_count: 4
skills:
- name: pardot-bulk-action-job
  slug: pardot-bulk-action-job
  url: https://artifacts.apis.io/pardot/skills/pardot-bulk-action-job.md
- name: pardot-engagement-activity-pull
  slug: pardot-engagement-activity-pull
  url: https://artifacts.apis.io/pardot/skills/pardot-engagement-activity-pull.md
- name: pardot-list-nurture-enrollment
  slug: pardot-list-nurture-enrollment
  url: https://artifacts.apis.io/pardot/skills/pardot-list-nurture-enrollment.md
- name: pardot-prospect-upsert
  slug: pardot-prospect-upsert
  url: https://artifacts.apis.io/pardot/skills/pardot-prospect-upsert.md
slug: pardot
tags:
- Marketing Automation
- B2B Marketing
- Lead Generation
- Email Marketing
- Salesforce
- Account Engagement
website: https://www.salesforce.com/marketing/b2b-automation/
---
