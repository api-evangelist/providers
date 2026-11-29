---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 123
  human_in_the_loop: 4
  name: Nuclei Agentic Access
  operation_count: 279
  slug: nuclei-agentic-access
  summary_line: 279 operations · 123 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Nuclei is an open source vulnerability scanner from ProjectDiscovery that uses YAML-based templates to find security issues in APIs, web apps, and infrastructure.
  name: Nuclei
  slug: nuclei
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The agents API from Nuclei — 4 operation(s) for agents.
  name: Nuclei Agents API
  slug: nuclei-agents-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Asset API from Nuclei — 12 operation(s) for asset.
  name: Nuclei Asset API
  slug: nuclei-asset-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The assets API from Nuclei — 9 operation(s) for assets.
  name: Nuclei Assets API
  slug: nuclei-assets-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The automations API from Nuclei — 2 operation(s) for automations.
  name: Nuclei Automations API
  slug: nuclei-automations-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The billing API from Nuclei — 1 operation(s) for billing.
  name: Nuclei Billing API
  slug: nuclei-billing-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The chaos API from Nuclei — 3 operation(s) for chaos.
  name: Nuclei Chaos API
  slug: nuclei-chaos-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The configurations API from Nuclei — 7 operation(s) for configurations.
  name: Nuclei Configurations API
  slug: nuclei-configurations-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The deprecated API from Nuclei — 3 operation(s) for deprecated.
  name: Nuclei Deprecated API
  slug: nuclei-deprecated-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The domains API from Nuclei — 2 operation(s) for domains.
  name: Nuclei Domains API
  slug: nuclei-domains-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The elog API from Nuclei — 1 operation(s) for elog.
  name: Nuclei Elog API
  slug: nuclei-elog-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The enumeration API from Nuclei — 2 operation(s) for enumeration.
  name: Nuclei Enumeration API
  slug: nuclei-enumeration-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The enumerations API from Nuclei — 20 operation(s) for enumerations.
  name: Nuclei Enumerations API
  slug: nuclei-enumerations-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The export API from Nuclei — 4 operation(s) for export.
  name: Nuclei Export API
  slug: nuclei-export-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The history API from Nuclei — 1 operation(s) for history.
  name: Nuclei History API
  slug: nuclei-history-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  conformant_ops: 1
  description: The internal API from Nuclei — 33 operation(s) for internal.
  name: Nuclei Internal API
  slug: nuclei-internal-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Leaks API from Nuclei — 5 operation(s) for leaks.
  name: Nuclei Leaks API
  slug: nuclei-leaks-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Payment API from Nuclei — 1 operation(s) for payment.
  name: Nuclei Payment API
  slug: nuclei-payment-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The results API from Nuclei — 7 operation(s) for results.
  name: Nuclei Results API
  slug: nuclei-results-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The retests API from Nuclei — 2 operation(s) for retests.
  name: Nuclei Retests API
  slug: nuclei-retests-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The scan API from Nuclei — 5 operation(s) for scan.
  name: Nuclei Scan API
  slug: nuclei-scan-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The scan_log API from Nuclei — 3 operation(s) for scan_log.
  name: Nuclei Scan Log API
  slug: nuclei-scan-log-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Scans API from Nuclei — 24 operation(s) for scans.
  name: Nuclei Scans API
  slug: nuclei-scans-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The stats API from Nuclei — 1 operation(s) for stats.
  name: Nuclei Stats API
  slug: nuclei-stats-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The tasks API from Nuclei — 2 operation(s) for tasks.
  name: Nuclei Tasks API
  slug: nuclei-tasks-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Team API from Nuclei — 2 operation(s) for team.
  name: Nuclei Team API
  slug: nuclei-team-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Template API from Nuclei — 4 operation(s) for template.
  name: Nuclei Template API
  slug: nuclei-template-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The template/v2 API from Nuclei — 1 operation(s) for template/v2.
  name: Nuclei Template/v2 API
  slug: nuclei-template-v2-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The templates API from Nuclei — 12 operation(s) for templates.
  name: Nuclei Templates API
  slug: nuclei-templates-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The usage API from Nuclei — 1 operation(s) for usage.
  name: Nuclei Usage API
  slug: nuclei-usage-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The User API from Nuclei — 3 operation(s) for user.
  name: Nuclei User API
  slug: nuclei-user-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The users API from Nuclei — 12 operation(s) for users.
  name: Nuclei Users API
  slug: nuclei-users-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The vuln API from Nuclei — 1 operation(s) for vuln.
  name: Nuclei Vuln API
  slug: nuclei-vuln-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Vulnerability API from Nuclei — 9 operation(s) for vulnerability.
  name: Nuclei Vulnerability API
  slug: nuclei-vulnerability-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Vulns API from Nuclei — 2 operation(s) for vulns.
  name: Nuclei Vulns API
  slug: nuclei-vulns-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The oauth API from Nuclei — 5 operation(s) for oauth.
  name: Nuclei OAUTH API
  slug: nuclei-oauth-api
artifact_total: 82
collections:
- collection_type: open
  name: PDCP agents API
  slug: open-nuclei-agents-api
- collection_type: open
  name: PDCP agents Asset API
  slug: open-nuclei-asset-api
- collection_type: open
  name: PDCP agents assets API
  slug: open-nuclei-assets-api
- collection_type: open
  name: PDCP agents automations API
  slug: open-nuclei-automations-api
- collection_type: open
  name: PDCP agents billing API
  slug: open-nuclei-billing-api
- collection_type: open
  name: PDCP agents chaos API
  slug: open-nuclei-chaos-api
- collection_type: open
  name: PDCP agents configurations API
  slug: open-nuclei-configurations-api
- collection_type: open
  name: PDCP agents deprecated API
  slug: open-nuclei-deprecated-api
- collection_type: open
  name: PDCP agents domains API
  slug: open-nuclei-domains-api
- collection_type: open
  name: PDCP agents elog API
  slug: open-nuclei-elog-api
- collection_type: open
  name: PDCP agents enumeration API
  slug: open-nuclei-enumeration-api
- collection_type: open
  name: PDCP agents enumerations API
  slug: open-nuclei-enumerations-api
- collection_type: open
  name: PDCP agents export API
  slug: open-nuclei-export-api
- collection_type: open
  name: PDCP agents history API
  slug: open-nuclei-history-api
- collection_type: open
  name: PDCP agents internal API
  slug: open-nuclei-internal-api
- collection_type: open
  name: PDCP agents Leaks API
  slug: open-nuclei-leaks-api
- collection_type: open
  name: PDCP agents oauth API
  slug: open-nuclei-oauth-api
- collection_type: open
  name: PDCP agents Payment API
  slug: open-nuclei-payment-api
- collection_type: open
  name: PDCP agents results API
  slug: open-nuclei-results-api
- collection_type: open
  name: PDCP agents retests API
  slug: open-nuclei-retests-api
- collection_type: open
  name: PDCP agents scan API
  slug: open-nuclei-scan-api
- collection_type: open
  name: PDCP agents scan_log API
  slug: open-nuclei-scan-log-api
- collection_type: open
  name: PDCP agents Scans API
  slug: open-nuclei-scans-api
- collection_type: open
  name: PDCP agents stats API
  slug: open-nuclei-stats-api
- collection_type: open
  name: PDCP agents tasks API
  slug: open-nuclei-tasks-api
- collection_type: open
  name: PDCP agents Team API
  slug: open-nuclei-team-api
- collection_type: open
  name: PDCP agents Template API
  slug: open-nuclei-template-api
- collection_type: open
  name: PDCP agents template/v2 API
  slug: open-nuclei-template-v2-api
- collection_type: open
  name: PDCP agents templates API
  slug: open-nuclei-templates-api
- collection_type: open
  name: PDCP agents usage API
  slug: open-nuclei-usage-api
- collection_type: open
  name: PDCP agents User API
  slug: open-nuclei-user-api
- collection_type: open
  name: PDCP agents users API
  slug: open-nuclei-users-api
- collection_type: open
  name: PDCP agents vuln API
  slug: open-nuclei-vuln-api
- collection_type: open
  name: PDCP agents Vulnerability API
  slug: open-nuclei-vulnerability-api
- collection_type: open
  name: PDCP agents Vulns API
  slug: open-nuclei-vulns-api
- collection_type: open
  name: PDCP API
  slug: open-nuclei
common:
- group: commercial
  href: https://artifacts.apis.io/nuclei/plans/nuclei-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuclei-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nuclei/rate-limits/nuclei-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuclei-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nuclei/finops/nuclei-finops.yml
  title: ''
  type: FinOps
  url: finops/nuclei-finops.yml
- group: other
  href: https://artifacts.apis.io/nuclei/capabilities/nuclei-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/nuclei-capability-edges.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/projectdiscovery/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/projectdiscovery/nuclei/blob/dev/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/projectdiscovery/nuclei/blob/dev/LICENSE
- group: agent
  href: https://artifacts.apis.io/nuclei/agentic-access/nuclei-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuclei-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nuclei/security/nuclei-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nuclei-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nuclei/security/nuclei-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nuclei-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nuclei/security/nuclei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuclei-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nuclei/authentication/nuclei-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuclei-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nuclei.projectdiscovery.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.projectdiscovery.io/tools/nuclei/overview
- group: docs
  title: ''
  type: Reference
  url: https://docs.projectdiscovery.io/api-reference/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/projectdiscovery
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/projectdiscovery/nuclei
- group: other
  title: ''
  type: Templates
  url: https://github.com/projectdiscovery/nuclei-templates
- group: other
  title: ''
  type: Cloud
  url: https://cloud.projectdiscovery.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.projectdiscovery.io/rss/
created: '2026-03-25'
description: Nuclei is an open source vulnerability scanner from ProjectDiscovery that uses YAML-based templates to find security issues in APIs, web apps, and infrastructure. It supports multiple protocols (HTTP, DNS, TCP, file), parallel scanning, CI/CD integration, and ships with thousands of community-contributed templates. The ProjectDiscovery Cloud Platform exposes a REST API for managing templates, scans, vulnerabilities, leaks, asset discovery, exports, and more.
finops:
- has_sources: false
  method: generated
  name: Nuclei Finops
  primary_unit: request
  service_category: API
  slug: nuclei-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nuclei.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.projectdiscovery.io over HTTP; 32 tools listed.
  name: Nuclei MCP Server
  slug: nuclei
modified: '2026-05-19'
name: Nuclei
nav: Providers
network: true
overview: 'Nuclei publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Agents API, Asset API, Assets API, and 33 more. Tagged areas include Security Testing, Testing, Vulnerability Scanning, DAST, and Open Source.


  The Nuclei catalog on APIs.io includes 1 Spectral governance ruleset.


  Nuclei''s developer surface includes authentication, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Nuclei Plans Pricing
  plan_count: 3
  slug: nuclei-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Nuclei Rate Limits
  slug: nuclei-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Nuclei API Rules
  rule_count: 56
  severity_counts:
    error: 36
    hint: 0
    info: 10
    warn: 10
  slug: nuclei-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    - against: base
      contribution: 3.05
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 34.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 53.8
    developer_ergonomics: 40.5
    discoverability: 60.0
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 65.0
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/nuclei/nuclei-2026-06-20T190508.png
security:
- kind: authentication
  name: Nuclei Authentication
  slug: nuclei-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nuclei Domain Security
  slug: nuclei-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nuclei Vulnerability Disclosure
  slug: nuclei-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nuclei Trust Center
  slug: nuclei-trust-center
  summary_line: SOC 2
slug: nuclei
tags:
- Security Testing
- Testing
- Vulnerability Scanning
- DAST
- Open Source
- Vulnerability Management
website: https://nuclei.projectdiscovery.io
---
