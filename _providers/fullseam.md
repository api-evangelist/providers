---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://fullseam.com
- group: company
  title: ''
  type: About
  url: https://fullseam.com/about
- group: other
  title: ''
  type: CaseStudies
  url: https://fullseam.com/case-studies
- group: start
  title: ''
  type: Login
  url: https://app.fullseam.com
- group: operate
  title: ''
  type: Support
  url: https://fullseam.com/book
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fullseam.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fullseam.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FullSeam
- group: auth
  title: ''
  type: Security
  url: https://fullseam.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://fullseam.com/security
- group: auth
  href: https://artifacts.apis.io/fullseam/security/fullseam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fullseam-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fullseam/security/fullseam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fullseam-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fullseam/security/fullseam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullseam-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fullseam/terms/fullseam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fullseam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fullseam/privacy/fullseam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fullseam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fullseam/compliance/fullseam-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fullseam-compliance.yml
- group: other
  href: https://artifacts.apis.io/fullseam/eligibility/fullseam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fullseam-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fullseam/data-license/fullseam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fullseam-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fullseam/close-plugin
created: '2026-07-17'
description: FullSeam builds AI agents for corporate accounting and finance operations teams, automating the manual work that happens outside traditional accounting software. Its agents handle accounts receivable (following up on payments, generating requested documentation, and entering invoices into customer AP portals), accounts payable (extracting invoices from multiple sources, matching them against purchase orders and contracts, chasing vendors for missing information, and categorizing expenses before posting to the general ledger), cash application, and reconciliation. FullSeam integrates with existing systems including QuickBooks, Xero, NetSuite, Sage, Bill, Stripe, HubSpot, Salesforce, and PandaDoc rather than requiring a platform migration, flagging exceptions with full context for human review and maintaining audit logs for compliance. Founded by the team behind TaxProper (acquired by Opendoor), FullSeam is a Y Combinator Winter 2026 company.
image: https://fullseam.com/static/frontend/fullseam-icon.svg
layout: provider
modified: '2026-07-19'
name: Fullseam
nav: Providers
network: true
overview: 'Fullseam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Finance, FinOps, and AI Agents.


  Fullseam''s developer surface includes support and 18 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 22.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fullseam/fullseam-2026-07-25T215257.png
security:
- kind: domain-security
  name: Fullseam Domain Security
  slug: fullseam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fullseam Vulnerability Disclosure
  slug: fullseam-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Fullseam Trust Center
  slug: fullseam-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, HIPAA
slug: fullseam
tags:
- Company
- Accounting
- Finance
- FinOps
- AI Agents
- Accounts Payable
- Accounts Receivable
- Reconciliation
- Cash Application
- Automation
- Fintech
website: https://fullseam.com
---
