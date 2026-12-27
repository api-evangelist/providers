---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.bmc.com/it-solutions/truesight-server-automation.html'', ''status'': 301, ''note'': ''declared website redirects to https://www.helixops.ai/products/truesight-server-automation.html — a different registrable domain (bmc.com -> helixops.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  title: BMC Software
  type: ParentCompany
  url: https://apis.io/providers/bmc-software/
- group: company
  title: ''
  type: Website
  url: http://www.bmc.com/it-solutions/truesight-server-automation.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bmc.com/xwiki/bin/view/Automation-DevSecOps/Server-Automation/BMC-BladeLogic-Server-Automation/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bmc.com/docs/tssa89/using-the-rest-apis-874261480.html
- group: company
  title: ''
  type: Blog
  url: https://www.bmc.com/blogs/
- group: build
  href: https://artifacts.apis.io/bladelogic/cli/bladelogic-cli.yml
  title: ''
  type: CLI
  url: cli/bladelogic-cli.yml
- group: agent
  href: https://artifacts.apis.io/bladelogic/llms/bladelogic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bladelogic-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bmc.com/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bmc.com/legal/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/bladelogic/security/bladelogic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bladelogic-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bmc.com/corporate/trust-center/compliance.html
- group: design
  href: https://artifacts.apis.io/bladelogic/conformance/bladelogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bladelogic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bladelogic/security/bladelogic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bladelogic-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bmc.com/corporate/trust-center/vulnerability-disclosure.html
- group: auth
  href: https://artifacts.apis.io/bladelogic/security/bladelogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bladelogic-domain-security.yml
created: '2026-07-17'
description: BladeLogic is a data center automation platform for provisioning, configuring, patching, and enforcing compliance across large fleets of physical, virtual, and cloud servers. Founded in 2001 and acquired by BMC Software in 2008, it shipped as BMC BladeLogic Server Automation and later TrueSight Server Automation. It exposes a Java-based command line interface (BLCLI) and an on-premises RESTful web services API (Swagger-specified) served from the customer's own Application Server, enabling CRUD automation of servers, jobs, patches, and the software Depot. Surfaced as a portfolio company of Battery Ventures and Bessemer Venture Partners and enriched with BMC's publicly documented developer, security, and compliance surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bladelogic.png
layout: provider
modified: '2026-07-18'
name: BladeLogic
nav: Providers
network: true
overview: 'BladeLogic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center Automation, Server Automation, Configuration Management, and Patch Management.


  BladeLogic''s developer surface includes documentation, API reference, engineering blog, CLI, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 20.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 23.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bladelogic/bladelogic-2026-07-25T203254.png
security:
- kind: domain-security
  name: BladeLogic Domain Security
  slug: bladelogic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BladeLogic Vulnerability Disclosure
  slug: bladelogic-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: BladeLogic Trust Center
  slug: bladelogic-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, ISO 27017:2015, ISO 27701:2019, ISO 27005:2022, ISO 27034-1:2011, ISO 27035-1:2023, CSA STAR, C5:2020, TISAX, NIST SP 800-171, TX-RAMP, VPAT (WCAG 2.1 AA)
slug: bladelogic
tags:
- Company
- Data Center Automation
- Server Automation
- Configuration Management
- Patch Management
- IT Operations
- DevOps
- Compliance
website: http://www.bmc.com/it-solutions/truesight-server-automation.html
---
