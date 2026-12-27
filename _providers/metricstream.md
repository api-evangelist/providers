---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Business REST APIs over the GRC Foundation object model — Area of Compliance, Asset, Asset Class, Control, Evidence, Exception, Financial Accounts, Function, Framework/Model Reference, Objectives, Pro
  name: MetricStream GRC Foundation APIs
  slug: metricstream-grc-foundation
- description: 'Business REST APIs for the Issues module — reporting issues and viewing issue details, so first-line users and upstream systems can flag weaknesses, gaps in internal controls and process deficiencies '
  name: MetricStream Issues APIs
  slug: metricstream-issues
- description: Business REST APIs for operational loss data — internal and external loss events, impacts, approval (loss) rules, default currency configuration and risk/regulatory event type mapping. 36 documented o
  name: MetricStream Loss Event Management APIs
  slug: metricstream-loss-event-management
- description: Business REST APIs for KRI/KPI metric definitions and metric data entry — create and maintain metric definitions and post metric data points into the GRC platform.
  name: MetricStream Metrics APIs
  slug: metricstream-metrics
- description: Business REST APIs for risk assessment tasks and the setup of risk aggregation weights used when rolling assessment scores up a risk hierarchy.
  name: MetricStream Risk Assessments APIs
  slug: metricstream-risk-assessments
- description: Business REST APIs for the Regulatory Engagement module — engagements with regulators and the tasks raised under them.
  name: MetricStream Regulatory Engagements APIs
  slug: metricstream-regulatory-engagements
- description: Business REST APIs for the Survey/Questionnaire module — creating questionnaires and initiating survey, scorecard and certification campaigns.
  name: MetricStream Surveys APIs
  slug: metricstream-surveys
- description: Business REST APIs for the Compliance module's test and self-assessment plans — creating and maintaining the plans that drive control testing cycles.
  name: MetricStream Self Assessment & Testing APIs
  slug: metricstream-self-assessment-testing
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/metricstream/lifecycle/metricstream-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/metricstream-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/metricstream/hosts/metricstream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metricstream-hosts.yml
- group: build
  href: https://artifacts.apis.io/metricstream/integrations/metricstream-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/metricstream-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/metricstream/vendors/metricstream-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metricstream-vendors.yml
- group: build
  href: https://artifacts.apis.io/metricstream/packages/metricstream-packages.yml
  title: ''
  type: SDKs
  url: packages/metricstream-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.metricstream.com/about-us/newsroom/recent-announcements/cyber-resilience-in-the-face-of-breach
- group: auth
  href: https://artifacts.apis.io/metricstream/security/metricstream-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/metricstream-trust-center.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://info.metricstream.com/ms-pricing.html
- group: company
  title: ''
  type: Website
  url: https://www.metricstream.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.metricstream.com/developer-portal.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.metricstream.com/api-developer-portal.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.metricstream.com/platform/apis.htm
- group: company
  title: ''
  type: Blog
  url: https://www.metricstream.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MetricStream
- group: operate
  title: ''
  type: Support
  url: https://www.metricstream.com/about-us/lets-talk.html
- group: start
  title: ''
  type: SignUp
  url: https://www.metricstream.com/about-us/get-started.htm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metricstream.com/customer-agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metricstream.com/about-us/privacy-policy.htm
- group: auth
  href: https://artifacts.apis.io/metricstream/conformance/metricstream-conformance.yml
  title: ''
  type: Compliance
  url: conformance/metricstream-conformance.yml
- group: agent
  href: https://artifacts.apis.io/metricstream/llms/metricstream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metricstream-llms.txt
- group: build
  href: https://artifacts.apis.io/metricstream/packages/metricstream-packages.yml
  title: ''
  type: Packages
  url: packages/metricstream-packages.yml
- group: design
  href: https://artifacts.apis.io/metricstream/conformance/metricstream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metricstream-conformance.yml
- group: design
  href: https://artifacts.apis.io/metricstream/errors/metricstream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metricstream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metricstream/lifecycle/metricstream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/metricstream-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/metricstream/security/metricstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metricstream-domain-security.yml
- group: design
  href: https://artifacts.apis.io/metricstream/conventions/metricstream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/metricstream-conventions.yml
- group: design
  href: https://artifacts.apis.io/metricstream/data-model/metricstream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metricstream-data-model.yml
- group: agent
  href: https://artifacts.apis.io/metricstream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/metricstream/changelog/metricstream-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/metricstream-changelog.yml
- group: other
  href: https://artifacts.apis.io/metricstream/privacy/metricstream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metricstream-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metricstream/compliance/metricstream-compliance.yml
  title: ''
  type: Attestations
  url: compliance/metricstream-compliance.yml
created: '2026-08-25'
description: MetricStream is a San Jose, California based enterprise software company and a market leader in integrated Governance, Risk, and Compliance (GRC) management, serving large regulated organizations across banking and financial services, insurance, healthcare, life sciences, energy, utilities, telecom, technology and manufacturing. Its AI-first Connected GRC platform unifies enterprise and operational risk, regulatory and corporate compliance, policy and document management, internal audit and SOX, IT and cyber risk, third-party and vendor risk, operational resilience and business continuity, ESG, and case and incident management on one data core. MetricStream publishes a public API developer portal describing its Business REST APIs — a family of OpenAPI-derived REST modules covering GRC Foundation objects, Issues, Loss Event Management, Metrics, Risk Assessments, Regulatory Engagements, Surveys and Self Assessment & Testing — that customers, partners and internal developers use
  to move GRC data in and out of a MetricStream instance over HTTPS.
image: https://www.metricstream.com/sites/default/files/2025-05/metricstream-logo.png
layout: provider
modified: '2026-08-25'
name: MetricStream
nav: Providers
network: true
overview: 'MetricStream is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Governance, Risk Management, Compliance, and GRC.


  MetricStream''s developer surface includes pricing, API reference, documentation, engineering blog, support, signup flow, changelog, and 24 more developer resources.'
plans:
- name: MetricStream Plans Pricing
  plan_count: 0
  slug: metricstream-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: MetricStream Rate Limits
  slug: metricstream-rate-limits
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 33.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.3
    discoverability: 80.4
    operational_transparency: 26.2
  previous_composite: 34.4
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metricstream/metricstream-2026-09-02T150529.png
security:
- kind: authentication
  name: MetricStream Authentication
  slug: metricstream-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: MetricStream Domain Security
  slug: metricstream-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MetricStream Vulnerability Disclosure
  slug: metricstream-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: MetricStream Trust Center
  slug: metricstream-trust-center
  summary_line: PCI DSS, HIPAA, GDPR
skill_count: 4
skills:
- name: metricstream-load-risk-register
  slug: metricstream-load-risk-register
  url: https://artifacts.apis.io/metricstream/skills/metricstream-load-risk-register.md
- name: metricstream-post-kri-metrics
  slug: metricstream-post-kri-metrics
  url: https://artifacts.apis.io/metricstream/skills/metricstream-post-kri-metrics.md
- name: metricstream-record-loss-event
  slug: metricstream-record-loss-event
  url: https://artifacts.apis.io/metricstream/skills/metricstream-record-loss-event.md
- name: metricstream-report-issue
  slug: metricstream-report-issue
  url: https://artifacts.apis.io/metricstream/skills/metricstream-report-issue.md
slug: metricstream
tags:
- Company
- Governance
- Risk Management
- Compliance
- GRC
- Audit
- Enterprise Software
- RegTech
- Cyber Risk
- Third-Party Risk Management
- Operational Resilience
- ESG
website: https://www.metricstream.com/
---
