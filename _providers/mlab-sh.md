---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: mlab Agentic Access
  operation_count: 62
  slug: mlab-sh-agentic-access
  summary_line: 62 operations · 25 acting
api_count: 1
apis:
- description: REST API for domain security scans, threat intel lookups, file analysis, and more.
  name: mlab.sh API
  slug: mlabsh-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Triage a pasted list of indicators in one call.
  name: mlab Batch Triage API
  slug: mlab-sh-batch-triage-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: The organization's shared investigation cases.
  name: mlab Cases API
  slug: mlab-sh-cases-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Threat intelligence for blockchain addresses.
  name: mlab Crypto API
  slug: mlab-sh-crypto-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Launch, monitor and retrieve automated domain security scans.
  name: mlab Domain Scan API
  slug: mlab-sh-domain-scan-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Mailbox type, spoofability and risk score for an email address.
  name: mlab Email Analysis API
  slug: mlab-sh-email-analysis-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Upload files and retrieve static analysis results.
  name: mlab File Scan API
  slug: mlab-sh-file-scan-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Tags on RedKit findings (false positive, accepted risk, fixed).
  name: mlab Finding Tags API
  slug: mlab-sh-finding-tags-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Service root and authentication check.
  name: mlab General API
  slug: mlab-sh-general-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Reputation of a file hash across known-good and known-bad reference sets.
  name: mlab Hash Lookup API
  slug: mlab-sh-hash-lookup-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Pull indicators out of raw text, with optional SMS threat scoring.
  name: mlab IOC Extraction API
  slug: mlab-sh-ioc-extraction-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Threat intelligence and geolocation for IP addresses.
  name: mlab IP Lookup API
  slug: mlab-sh-ip-lookup-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Inspect your remaining scan quota.
  name: mlab Limits API
  slug: mlab-sh-limits-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Vendor and structure of a MAC address.
  name: mlab MAC Lookup API
  slug: mlab-sh-mac-lookup-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Numbering-plan analysis of a phone number.
  name: mlab Phone Analysis API
  slug: mlab-sh-phone-analysis-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Launch and follow RedKit web audits.
  name: mlab Red Kit API
  slug: mlab-sh-redkit-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: 'Workflows that chain checks on the organization''s verified domains: read the block catalog, create, check, save, publish, export and import flows, run them and read their runs. Start with `GET /flows/'
  name: mlab RedKit Flows API
  slug: mlab-sh-redkit-flows-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Recurring domain scans and RedKit audits.
  name: mlab Scheduled Scans API
  slug: mlab-sh-scheduled-scans-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: SSL/TLS certificate history for a domain.
  name: mlab SSL API
  slug: mlab-sh-ssl-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Structural analysis of a URL, with optional redirect resolution.
  name: mlab URL Analysis API
  slug: mlab-sh-url-analysis-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Read the open vulnerabilities of the monitored assets, the infrastructure inventory and the exceptions register. Team and Enterprise.
  name: mlab Vulnerability Monitoring API
  slug: mlab-sh-vulnerability-monitoring-api
- baseURL: https://mlab.sh
  baseurl_source: declared
  description: Signed webhook endpoints an integration registers for itself (the n8n trigger does). Permission `webhooks.manage`, never included in full access. Members manage every endpoint from Organization → Aler
  name: mlab Webhooks API
  slug: mlab-sh-webhooks-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/mlab-sh/capabilities/mlab-sh-capability-edges.yml
  title: mlab Business Capability Map
  type: CapabilityMap
  url: capabilities/mlab-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mlab-sh/agentic-access/mlab-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mlab-sh-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mlab-sh/plans/mlab-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mlab-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mlab-sh/rules/mlab-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/mlab-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/mlab-sh/json-ld/mlab-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mlab-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/mlab-sh/vocabulary/mlab-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mlab-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mlab-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mlab-sh/data-model/mlab-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mlab-sh-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mlab-sh/security/mlab-sh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mlab-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mlab-sh/authentication/mlab-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mlab-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/mlab-sh/errors/mlab-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mlab-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mlab-sh/conformance/mlab-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mlab-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mlab-sh/llms/mlab-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mlab-sh-llms.txt
- group: auth
  href: https://artifacts.apis.io/mlab-sh/well-known/mlab-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mlab-sh-security.txt
- group: auth
  href: https://artifacts.apis.io/mlab-sh/well-known/mlab-sh-ir-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mlab-sh-ir-security.txt
- group: auth
  href: https://artifacts.apis.io/mlab-sh/well-known/mlab-sh-actors-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mlab-sh-actors-security.txt
- group: auth
  href: https://artifacts.apis.io/mlab-sh/well-known/mlab-sh-academy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mlab-sh-academy-security.txt
- group: agent
  href: https://artifacts.apis.io/mlab-sh/well-known/mlab-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mlab-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/mlab-sh/hosts/mlab-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mlab-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/mlab-sh/vendors/mlab-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mlab-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/mlab-sh/packages/mlab-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/mlab-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/mlab-sh/packages/mlab-sh-packages.yml
  title: ''
  type: Packages
  url: packages/mlab-sh-packages.yml
- group: auth
  href: https://artifacts.apis.io/mlab-sh/security/mlab-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mlab-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mlab-sh/security/mlab-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mlab-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mlab.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.mlab.sh/docs/mlab.sh
- group: company
  title: ''
  type: Blog
  url: https://mlab.sh/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://mlab.sh/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://doc.mlab.sh/docs/mlab.sh/developer/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.mlab.sh/docs/mlab.sh/getting-started/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mlab-sh
- group: start
  title: ''
  type: Login
  url: https://mlab.sh/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://mlab.sh/auth/register
- group: commercial
  title: ''
  type: Pricing
  url: https://mlab.sh/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mlab.sh/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mlab.sh/legal/tos
created: '2026-11-18'
description: mlab provides a comprehensive IOC and file intelligence platform built in France by Cyber Dream. It offers analysis of IPs, domains, hashes, and files, along with attack surface discovery, detection, governance, and training tools for security teams. The service integrates threat intelligence, incident response, and SOAR capabilities to help organizations improve their cybersecurity posture.
image: https://mlab.sh/assets/imgs/banner.png
jsonld:
- class_count: 23
  name: Mlab Sh Context
  property_count: 148
  slug: mlab-sh-context
layout: provider
modified: '2026-11-18'
name: mlab
nav: Providers
network: true
overview: 'mlab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Batch Triage API, Cases API, Crypto API, and 19 more. Tagged areas include Security, Threat Intelligence, IOC, File Analysis, and Cybersecurity.


  The mlab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mlab''s developer surface includes authentication, documentation, engineering blog, changelog, API reference, getting-started guide, signup flow, and 29 more developer resources.'
plans:
- name: mlab Plans Pricing
  plan_count: 4
  slug: mlab-sh-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: mlab API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: mlab-sh-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.95
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: mlab Authentication
  slug: mlab-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mlab Domain Security
  slug: mlab-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: mlab Vulnerability Disclosure
  slug: mlab-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: mlab-sh-create-case-with-indicator-and-comment
  slug: mlab-sh-create-case-with-indicator-and-comment
  url: https://artifacts.apis.io/mlab-sh/skills/mlab-sh-create-case-with-indicator-and-comment.md
- name: mlab-sh-lookup-crypto-addresses
  slug: mlab-sh-lookup-crypto-addresses
  url: https://artifacts.apis.io/mlab-sh/skills/mlab-sh-lookup-crypto-addresses.md
- name: mlab-sh-manage-webhooks
  slug: mlab-sh-manage-webhooks
  url: https://artifacts.apis.io/mlab-sh/skills/mlab-sh-manage-webhooks.md
- name: mlab-sh-redkit-audit
  slug: mlab-sh-redkit-audit
  url: https://artifacts.apis.io/mlab-sh/skills/mlab-sh-redkit-audit.md
slug: mlab-sh
tags:
- Security
- Threat Intelligence
- IOC
- File Analysis
- Cybersecurity
website: https://mlab.sh/
---
