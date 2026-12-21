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
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 4
apis:
- description: 'REST API for the Diligent One Platform (formerly HighBond) covering the governance, risk, and compliance surface - organizations, projects, control tests, risks, controls, issues, frameworks, results '
  name: Diligent HighBond API (Diligent One)
  slug: diligent-highbond-api
- description: GraphQL API for Diligent Entities - managing company/legal-entity records, their structure, obligations, and legal characteristics, plus an Entities Reports API. Root-level mutations create, update, a
  name: Diligent Entities API
  slug: diligent-entities-api
- description: Developer interface for the Diligent ESG platform, used to send activity-entry (usage) data into Diligent ESG from internal systems for sustainability and emissions reporting. REST over HTTPS with JSO
  name: Diligent ESG API
  slug: diligent-esg-api
- description: 'REST API built around standard HTTPS requests with JSON responses for the Diligent Workflow product. Reports across Business Areas, Job Owners, Jobs, Tasks, Campaigns, and expiries, plus creating and '
  name: Diligent Workflow API
  slug: diligent-workflow-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://www.diligent.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/diligent-boards/security/diligent-boards-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/diligent-boards-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/diligent-boards/security/diligent-boards-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/diligent-boards-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/diligent-boards/security/diligent-boards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diligent-boards-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/diligent
- group: company
  title: ''
  type: Website
  url: https://www.diligent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.diligent.com/
- group: company
  title: ''
  type: Partners
  url: https://www.diligent.com/company/partners
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.diligent.com/docs/api_terms_of_use
- group: other
  title: ''
  type: BoardManagement
  url: https://www.diligent.com/lp/more-than-a-board-portal
- group: commercial
  href: https://artifacts.apis.io/diligent-boards/terms/diligent-boards-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diligent-boards-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diligent-boards/eligibility/diligent-boards-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diligent-boards-eligibility.yml
created: '2026-07-05'
description: Diligent Corporation is a governance, risk, and compliance (GRC) software company best known for its board management portal (Diligent Boards / Boardbooks) and the broader Diligent One Platform, which unifies board management, enterprise risk, audit, compliance, entity management, and ESG. The board portal itself is a security-hardened product with no public developer API - it is integrated through SSO (SAML 2.0), SCIM provisioning, and packaged connectors (Okta, Microsoft 365/Teams, Zoom, DocuSign). Diligent does, however, publish a real developer portal at developer.diligent.com covering the GRC side of the platform - the HighBond (Diligent One) REST API for audit/risk/compliance data, a GraphQL Entities API for legal-entity and subsidiary management, an ESG API for activity/usage data, and a Workflow API for jobs, tasks, and campaigns. API access is customer/partner-gated (a HighBond API key or SSO-scoped token is required) and pricing is quote-based via Diligent sales.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/diligent-boards.png
layout: provider
modified: '2026-10-06'
name: Diligent
nav: Providers
network: true
overview: 'Diligent is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Governance, Risk Management, Compliance, GRC, and Board Management.


  Diligent''s developer surface includes engineering blog, documentation, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diligent-boards/diligent-boards-2026-07-25T212042.png
security:
- kind: domain-security
  name: Diligent Domain Security
  slug: diligent-boards-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Diligent Vulnerability Disclosure
  slug: diligent-boards-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Diligent Trust Center
  slug: diligent-boards-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR
slug: diligent-boards
tags:
- Governance
- Risk Management
- Compliance
- GRC
- Board Management
- Audit
- Entity Management
- ESG
- Enterprise
website: https://www.diligent.com/
---
