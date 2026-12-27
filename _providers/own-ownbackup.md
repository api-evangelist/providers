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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salesforce.com/
- group: agent
  href: https://artifacts.apis.io/own-ownbackup/well-known/own-ownbackup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/own-ownbackup-well-known.yml
- group: other
  href: https://artifacts.apis.io/own-ownbackup/hosts/own-ownbackup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/own-ownbackup-hosts.yml
- group: other
  href: https://artifacts.apis.io/own-ownbackup/vendors/own-ownbackup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/own-ownbackup-vendors.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: company
  title: ''
  type: Website
  url: https://www.owndata.com/
- group: operate
  title: ''
  type: Support
  url: https://support.owndata.com/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.owndata.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://www.owndata.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.owndata.com/log-in
- group: company
  title: ''
  type: Blog
  url: https://www.owndata.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/platform/cloud-data-security/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ownbackup.com/
- group: design
  href: https://artifacts.apis.io/own-ownbackup/lifecycle/own-ownbackup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/own-ownbackup-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/own-ownbackup/security/own-ownbackup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/own-ownbackup-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.owndata.com/trust
- group: auth
  href: https://artifacts.apis.io/own-ownbackup/security/own-ownbackup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/own-ownbackup-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.owndata.com/legal/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/own-ownbackup/security/own-ownbackup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/own-ownbackup-domain-security.yml
- group: other
  href: https://artifacts.apis.io/own-ownbackup/compliance/own-ownbackup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/own-ownbackup-compliance.yml
coverage:
  checked: '2026-11-25'
  detail: owndata.com/api 301-redirects to apidocs.ownbackup.com, which no longer resolves in DNS, and no OpenAPI, llms.txt, package or GitHub org exists on any Own host; the only MCP-shaped path (support.owndata.com/mcp/v1) answers 401 to anonymous and control requests alike.
  evidence:
  - status: 401
    url: https://support.owndata.com/mcp/v1
  - status: 200
    url: https://www.owndata.com/
  - status: 301
    url: https://www.owndata.com/api
  - status: 0
    url: https://apidocs.ownbackup.com/
  - status: 404
    url: https://www.owndata.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'Own (formerly OwnBackup, now Own from Salesforce) is a SaaS data protection platform that provides backup, recovery, archiving, sandbox seeding, and data security and compliance for cloud applications including Salesforce, Microsoft Dynamics 365, and ServiceNow. Founded in 2015 and acquired by Salesforce in 2024, Own helps organizations protect and manage the data held in their business-critical SaaS systems against loss, corruption, and compliance risk. Own is delivered as a managed product rather than a public developer API platform: it operates a public system status page and a trust center listing its security certifications (SOC 2, ISO 27001/27701, FedRAMP, HDS, GDPR, HIPAA/HITECH) and a published vulnerability disclosure policy, but does not currently publish an open, self-serve REST/OpenAPI developer surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/own-ownbackup.png
layout: provider
modified: '2026-08-21'
name: Own (OwnBackup)
nav: Providers
network: true
overview: 'Own (OwnBackup) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Data Protection, Backup, and Recovery.


  Own (OwnBackup)''s developer surface includes documentation, support, signup flow, engineering blog, pricing, and 16 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 20.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 16.7
  previous_composite: 23.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/own-ownbackup/own-ownbackup-2026-08-07T191153.png
security:
- kind: domain-security
  name: Own (OwnBackup) Domain Security
  slug: own-ownbackup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Own (OwnBackup) Vulnerability Disclosure
  slug: own-ownbackup-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Own (OwnBackup) Trust Center
  slug: own-ownbackup-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: own-ownbackup
tags:
- Company
- Infrastructure
- Data Protection
- Backup
- Recovery
- Data Security
- Compliance
- Salesforce
- Software-as-a-Service
website: https://www.owndata.com/
---
