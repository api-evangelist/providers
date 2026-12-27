---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  - sandbox
  - '{''url'': ''https://www.liberateinc.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.liberate.ai/ — a different registrable domain (liberateinc.com -> liberate.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://integration.liberateinc.io
  baseurl_source: declared
  description: Advance workflow instances that are paused on an intermediate event.
  name: Liberate Innovations Events API
  slug: liberate-innovations-events-api
- baseURL: https://integration.liberateinc.io
  baseurl_source: declared
  description: Start workflow orchestrations and pass context data into them.
  name: Liberate Innovations Workflows API
  slug: liberate-innovations-workflows-api
artifact_total: 10
collections:
- collection_type: open
  name: Liberate Orchestration Platform Events API
  slug: open-liberate-innovations-events-api
- collection_type: open
  name: Liberate Orchestration Platform Events Workflows API
  slug: open-liberate-innovations-workflows-api
common:
- group: agent
  href: https://artifacts.apis.io/liberate-innovations/mcp/liberate-innovations-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/liberate-innovations-mcp.yml
- group: other
  href: https://artifacts.apis.io/liberate-innovations/overlays/liberate-innovations-orchestration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liberate-innovations-orchestration-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/liberate-innovations/security/liberate-innovations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liberate-innovations-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.liberateinc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liberateinc.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.liberateinc.com/docs/calling-a-workflow
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.liberateinc.com/docs/overview
- group: company
  title: ''
  type: Website
  url: https://www.liberateinc.com/
- group: company
  title: ''
  type: Blog
  url: https://www.liberateinc.com/blog
- group: company
  title: ''
  type: News
  url: https://www.liberateinc.com/news
- group: build
  title: ''
  type: Integrations
  url: https://www.liberateinc.com/integrations
- group: other
  title: ''
  type: Glossary
  url: https://www.liberateinc.com/glossary
- group: other
  title: ''
  type: Resources
  url: https://www.liberateinc.com/resources
- group: company
  title: ''
  type: Careers
  url: https://www.liberateinc.com/careers
- group: company
  title: ''
  type: About
  url: https://www.liberateinc.com/about
- group: start
  title: ''
  type: SignUp
  url: https://www.liberateinc.com/request-demo
- group: start
  title: ''
  type: Login
  url: https://app.liberateinc.com/login
- group: operate
  title: ''
  type: Support
  url: https://signup.liberateinc.com/contact-us
- group: other
  title: ''
  type: Discussions
  url: https://docs.liberateinc.com/discuss
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.liberateinc.com/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liberateinc.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liberateinc.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/liberate-innovations/security/liberate-innovations-trust-center.yml
  title: ''
  type: Compliance
  url: security/liberate-innovations-trust-center.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/liberateinc.com/trust/a3f4px3jh3gd2prixhl6
- group: auth
  title: ''
  type: SecurityOverview
  url: https://www.liberateinc.com/security
- group: agent
  href: https://artifacts.apis.io/liberate-innovations/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/liberate-innovations/llms/liberate-innovations-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liberate-innovations-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liberate-inc/
- group: commercial
  href: https://artifacts.apis.io/liberate-innovations/terms/liberate-innovations-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liberate-innovations-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liberate-innovations/privacy/liberate-innovations-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liberate-innovations-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liberate-innovations/compliance/liberate-innovations-compliance.yml
  title: ''
  type: Attestations
  url: compliance/liberate-innovations-compliance.yml
- group: other
  href: https://artifacts.apis.io/liberate-innovations/eligibility/liberate-innovations-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liberate-innovations-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liberate-innovations/ai-preferences/liberate-innovations-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liberate-innovations-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liberate-innovations/data-license/liberate-innovations-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liberate-innovations-data-license.yml
created: '2026-07-17'
description: Liberate Innovations, Inc. (trading as Liberate) is a Palo Alto, California company building insurance-native AI agents for sales, servicing, and claims. Its voice, email, and SMS AI resolves customer inquiries end to end — verifying identity, gathering loss details, and filing a claim without a human rep — and writes the results straight into the carrier's or agency's core systems. Underneath the customer-facing agents sits the Liberate Orchestration Platform, a visual workflow engine where developers compose modular workflows from connections, events, tasks, and decision tables, with JSONata transformations, release management across QA and production environments, and correlation-level session reporting. The platform is driven over a small documented HTTP API that starts workflows by slug and advances paused instances with intermediate events. Liberate integrates with Guidewire, Duck Creek, Salesforce, Vertafore, Applied, EZLynx, Insuresoft, TurboRater, Verisk, CCC, CoreLogic,
  Snapsheet, and Microsoft Outlook.
image: https://cdn.prod.website-files.com/69d93976ca90059d5696cd0b/69d93976ca90059d5696cef7_Webclip.png
layout: provider
modified: '2026-07-19'
name: Liberate Innovations
nav: Providers
network: true
overview: 'Liberate Innovations publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Events API and Workflows API. Tagged areas include Company, Insurance, Insurtech, Artificial Intelligence, and Voice AI.


  The Liberate Innovations catalog on APIs.io includes 1 Spectral governance ruleset.


  Liberate Innovations'' developer surface includes documentation, API reference, getting-started guide, engineering blog, product news, signup flow, support, and 27 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Liberate Innovations API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: liberate-innovations-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 16.6
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.51
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 15.9
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 36.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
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
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/liberate-innovations/liberate-innovations-2026-07-25T225018.png
security:
- kind: authentication
  name: Liberate Innovations Authentication
  slug: liberate-innovations-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Liberate Innovations Domain Security
  slug: liberate-innovations-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Liberate Innovations Trust Center
  slug: liberate-innovations-trust-center
  summary_line: SOC 2, HIPAA, PCI DSS, GDPR, CCPA, ISO 27001, FedRAMP
skill_count: 2
skills:
- name: liberate-advance-workflow
  slug: liberate-innovations-advance-workflow
  url: https://artifacts.apis.io/liberate-innovations/skills/liberate-innovations-advance-workflow.md
- name: liberate-start-workflow
  slug: liberate-innovations-start-workflow
  url: https://artifacts.apis.io/liberate-innovations/skills/liberate-innovations-start-workflow.md
slug: liberate-innovations
tags:
- Company
- Insurance
- Insurtech
- Artificial Intelligence
- Voice AI
- Conversational AI
- Workflow Orchestration
- Claims Automation
- Integration
- Contact Center
website: https://www.liberateinc.com/
---
