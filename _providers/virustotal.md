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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 11
  name: VirusTotal Agentic Access
  operation_count: 206
  slug: virustotal-agentic-access
  summary_line: 206 operations · 56 acting · 11 human-in-the-loop
api_count: 1
apis:
- description: Enterprise add-on (formerly Mandiant Advantage ASM). Discovers and monitors an organisation's external attack surface, scoring exposures and prioritising remediation.
  name: Google Threat Intelligence - Attack Surface Management (ASM)
  slug: google-threat-intelligence-attack-surface-management-asm
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Access Control - Group Management
  name: VirusTotal Access Control - Group Management API
  slug: virustotal-access-control-group-management-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Access Control - Quota Management
  name: VirusTotal Access Control - Quota Management API
  slug: virustotal-access-control-quota-management-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Access Control - Service Account Management
  name: VirusTotal Access Control - Service Account Management API
  slug: virustotal-access-control-service-account-management-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Access Control - User Management
  name: VirusTotal Access Control - User Management API
  slug: virustotal-access-control-user-management-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Feeds - Domain intelligence feed
  name: VirusTotal IoC Feeds - Domain intelligence feed API
  slug: virustotal-ioc-feeds-domain-intelligence-feed-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Feeds - File intelligence feed
  name: VirusTotal IoC Feeds - File intelligence feed API
  slug: virustotal-ioc-feeds-file-intelligence-feed-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Feeds - IP intelligence feed
  name: VirusTotal IoC Feeds - IP intelligence feed API
  slug: virustotal-ioc-feeds-ip-intelligence-feed-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Feeds - Sandbox analyses feed
  name: VirusTotal IoC Feeds - Sandbox analyses feed API
  slug: virustotal-ioc-feeds-sandbox-analyses-feed-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Feeds - URL intelligence feed
  name: VirusTotal IoC Feeds - URL intelligence feed API
  slug: virustotal-ioc-feeds-url-intelligence-feed-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Analyses, Submissions & Operations
  name: VirusTotal IoC Investigation - Analyses, Submissions & Operations API
  slug: virustotal-ioc-investigation-analyses-submissions-operations-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Attack Tactics
  name: VirusTotal IoC Investigation - Attack Tactics API
  slug: virustotal-ioc-investigation-attack-tactics-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Attack Techniques
  name: VirusTotal IoC Investigation - Attack Techniques API
  slug: virustotal-ioc-investigation-attack-techniques-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Comments
  name: VirusTotal IoC Investigation - Comments API
  slug: virustotal-ioc-investigation-comments-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Domains & Resolutions
  name: VirusTotal IoC Investigation - Domains & Resolutions API
  slug: virustotal-ioc-investigation-domains-resolutions-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Files
  name: VirusTotal IoC Investigation - Files API
  slug: virustotal-ioc-investigation-files-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Files Behaviours
  name: VirusTotal IoC Investigation - Files Behaviours API
  slug: virustotal-ioc-investigation-files-behaviours-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - IP addresses
  name: VirusTotal IoC Investigation - IP addresses API
  slug: virustotal-ioc-investigation-ip-addresses-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Popular Threat Categories
  name: VirusTotal IoC Investigation - Popular Threat Categories API
  slug: virustotal-ioc-investigation-popular-threat-categories-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Search & Metadata
  name: VirusTotal IoC Investigation - Search & Metadata API
  slug: virustotal-ioc-investigation-search-metadata-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - URLs
  name: VirusTotal IoC Investigation - URLs API
  slug: virustotal-ioc-investigation-urls-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: IoC Investigation - Zipping files
  name: VirusTotal IoC Investigation - Zipping files API
  slug: virustotal-ioc-investigation-zipping-files-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Private Scanning - Analyses
  name: VirusTotal Private Scanning - Analyses API
  slug: virustotal-private-scanning-analyses-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Private Scanning - Files
  name: VirusTotal Private Scanning - Files API
  slug: virustotal-private-scanning-files-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Private Scanning - Files Behaviours
  name: VirusTotal Private Scanning - Files Behaviours API
  slug: virustotal-private-scanning-files-behaviours-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Private Scanning - URLs
  name: VirusTotal Private Scanning - URLs API
  slug: virustotal-private-scanning-urls-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Private Scanning - Zipping files
  name: VirusTotal Private Scanning - Zipping files API
  slug: virustotal-private-scanning-zipping-files-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Threat Graphs
  name: VirusTotal Threat Graphs API
  slug: virustotal-threat-graphs-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Threat Graphs Permissions & ACL
  name: VirusTotal Threat Graphs Permissions & ACL API
  slug: virustotal-threat-graphs-permissions-acl-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: Threat Landscape & Vulnerability Intelligence & Reports & Analysis
  name: VirusTotal Threat Landscape & Vulnerability Intelligence & Reports & Analysis API
  slug: virustotal-threat-landscape-vulnerability-intelligence-reports-analysis-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: YARA Hunting - IoC Stream
  name: VirusTotal YARA Hunting - IoC Stream API
  slug: virustotal-yara-hunting-ioc-stream-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: YARA Hunting - Livehunt
  name: VirusTotal YARA Hunting - Livehunt API
  slug: virustotal-yara-hunting-livehunt-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: YARA Hunting - Retrohunt
  name: VirusTotal YARA Hunting - Retrohunt API
  slug: virustotal-yara-hunting-retrohunt-api
- baseURL: https://www.virustotal.com/api/v3
  baseurl_source: declared
  description: YARA Hunting - Rules
  name: VirusTotal YARA Hunting - Rules API
  slug: virustotal-yara-hunting-rules-api
- baseURL: https://www.virustotal.com/api/v3/dtm
  baseurl_source: declared
  description: The Alert Analysis API from VirusTotal, for alert analysis.
  name: VirusTotal Alert Analysis API
  slug: virustotal-alert-analysis-api
- baseURL: https://www.virustotal.com/api/v3/dtm
  baseurl_source: declared
  description: The Alert Audit API from VirusTotal, for alert audit.
  name: VirusTotal Alert Audit API
  slug: virustotal-alert-audit-api
- baseURL: https://www.virustotal.com/api/v3/dtm
  baseurl_source: declared
  description: The DTM Alerts API from VirusTotal, for dtm alerts.
  name: VirusTotal DTM Alerts API
  slug: virustotal-dtm-alerts-api
- baseURL: https://www.virustotal.com/api/v3/dtm
  baseurl_source: declared
  description: The DTM Docs API from VirusTotal, for dtm docs.
  name: VirusTotal DTM Docs API
  slug: virustotal-dtm-docs-api
- baseURL: https://www.virustotal.com/api/v3/dtm
  baseurl_source: declared
  description: The Email Settings API from VirusTotal, for email settings.
  name: VirusTotal Email Settings API
  slug: virustotal-email-settings-api
- baseURL: https://www.virustotal.com/api/v3/dtm
  baseurl_source: declared
  description: The Monitors API from VirusTotal, for monitors.
  name: VirusTotal Monitors API
  slug: virustotal-monitors-api
- baseURL: https://www.virustotal.com/api/v3/dtm
  baseurl_source: declared
  description: The Verified Domains API from VirusTotal, for verified domains.
  name: VirusTotal Verified Domains API
  slug: virustotal-verified-domains-api
artifact_total: 160
collections:
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management API
  slug: open-virustotal-access-control-group-management-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Access Control - Quota Management API
  slug: open-virustotal-access-control-quota-management-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Access Control - Service Account Management API
  slug: open-virustotal-access-control-service-account-management-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Access Control - User Management API
  slug: open-virustotal-access-control-user-management-api
- collection_type: open
  name: VirusTotal API v3 - Access Control
  slug: open-virustotal-access-control
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Feeds - Domain intelligence feed API
  slug: open-virustotal-ioc-feeds-domain-intelligence-feed-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Feeds - File intelligence feed API
  slug: open-virustotal-ioc-feeds-file-intelligence-feed-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Feeds - IP intelligence feed API
  slug: open-virustotal-ioc-feeds-ip-intelligence-feed-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Feeds - Sandbox analyses feed API
  slug: open-virustotal-ioc-feeds-sandbox-analyses-feed-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Feeds - URL intelligence feed API
  slug: open-virustotal-ioc-feeds-url-intelligence-feed-api
- collection_type: open
  name: VirusTotal API v3 - IoC Feeds
  slug: open-virustotal-ioc-feeds
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Analyses, Submissions & Operations API
  slug: open-virustotal-ioc-investigation-analyses-submissions-operations-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Attack Tactics API
  slug: open-virustotal-ioc-investigation-attack-tactics-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Attack Techniques API
  slug: open-virustotal-ioc-investigation-attack-techniques-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Comments API
  slug: open-virustotal-ioc-investigation-comments-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Domains & Resolutions API
  slug: open-virustotal-ioc-investigation-domains-resolutions-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Files API
  slug: open-virustotal-ioc-investigation-files-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Files Behaviours API
  slug: open-virustotal-ioc-investigation-files-behaviours-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - IP addresses API
  slug: open-virustotal-ioc-investigation-ip-addresses-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Popular Threat Categories API
  slug: open-virustotal-ioc-investigation-popular-threat-categories-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Search & Metadata API
  slug: open-virustotal-ioc-investigation-search-metadata-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - URLs API
  slug: open-virustotal-ioc-investigation-urls-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management IoC Investigation - Zipping files API
  slug: open-virustotal-ioc-investigation-zipping-files-api
- collection_type: open
  name: VirusTotal API v3 - IoC Investigation
  slug: open-virustotal-ioc-investigation
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Private Scanning - Analyses API
  slug: open-virustotal-private-scanning-analyses-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Private Scanning - Files API
  slug: open-virustotal-private-scanning-files-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Private Scanning - Files Behaviours API
  slug: open-virustotal-private-scanning-files-behaviours-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Private Scanning - URLs API
  slug: open-virustotal-private-scanning-urls-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Private Scanning - Zipping files API
  slug: open-virustotal-private-scanning-zipping-files-api
- collection_type: open
  name: VirusTotal API v3 - Private Scanning
  slug: open-virustotal-private-scanning
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Threat Graphs API
  slug: open-virustotal-threat-graphs-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Threat Graphs Permissions & ACL API
  slug: open-virustotal-threat-graphs-permissions-acl-api
- collection_type: open
  name: VirusTotal API v3 - Threat Graphs
  slug: open-virustotal-threat-graphs
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management Threat Landscape & Vulnerability Intelligence & Reports & Analysis API
  slug: open-virustotal-threat-landscape-vulnerability-intelligence-reports-analysis-api
- collection_type: open
  name: VirusTotal API v3 - Threat Landscape and Vulnerability Intelligence
  slug: open-virustotal-threat-landscape
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management YARA Hunting - IoC Stream API
  slug: open-virustotal-yara-hunting-ioc-stream-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management YARA Hunting - Livehunt API
  slug: open-virustotal-yara-hunting-livehunt-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management YARA Hunting - Retrohunt API
  slug: open-virustotal-yara-hunting-retrohunt-api
- collection_type: open
  name: VirusTotal API v3 - Access Control Access Control - Group Management YARA Hunting - Rules API
  slug: open-virustotal-yara-hunting-rules-api
- collection_type: open
  name: VirusTotal API v3 - YARA Hunting (Livehunt, Retrohunt, IoC Stream)
  slug: open-virustotal-yara-hunting
common:
- group: agent
  href: https://artifacts.apis.io/virustotal/mcp/virustotal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/virustotal-mcp.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.virustotal.com/reference
- group: design
  href: https://artifacts.apis.io/virustotal/rules/virustotal-rules.yml
  title: ''
  type: Spectral
  url: rules/virustotal-rules.yml
- group: design
  href: https://artifacts.apis.io/virustotal/rules/virustotal-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/virustotal-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/virustotal/json-ld/virustotal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/virustotal-context.jsonld
- group: agent
  href: https://artifacts.apis.io/virustotal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/virustotal/data-model/virustotal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/virustotal-data-model.yml
- group: design
  href: https://artifacts.apis.io/virustotal/errors/virustotal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/virustotal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/virustotal/conformance/virustotal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virustotal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/virustotal/llms/virustotal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virustotal-llms.txt
- group: agent
  href: https://artifacts.apis.io/virustotal/well-known/virustotal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/virustotal-well-known.yml
- group: other
  href: https://artifacts.apis.io/virustotal/hosts/virustotal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/virustotal-hosts.yml
- group: build
  href: https://artifacts.apis.io/virustotal/integrations/virustotal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/virustotal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/virustotal/vendors/virustotal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/virustotal-vendors.yml
- group: build
  href: https://artifacts.apis.io/virustotal/packages/virustotal-packages.yml
  title: ''
  type: Packages
  url: packages/virustotal-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://virustotal.readme.io/reference/getting-started
- group: other
  href: https://artifacts.apis.io/virustotal/capabilities/virustotal-capability-edges.yml
  title: VirusTotal Business Capability Map
  type: CapabilityMap
  url: capabilities/virustotal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/virustotal/agentic-access/virustotal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/virustotal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/virustotal/security/virustotal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virustotal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/virustotal/authentication/virustotal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/virustotal-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.virustotal.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.virustotal.com/reference/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VirusTotal
- group: company
  title: ''
  type: Blog
  url: https://blog.virustotal.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: docs
  title: GTI API v3 — Full Spec (official, upstream)
  type: OpenAPI
  url: https://storage.googleapis.com/gtidocresources/guides/GTI_API_v3_openapi_spec_10022025.json
- group: docs
  title: GTI ASM — Attack Surface Management
  type: OpenAPI
  url: https://gtidocs.virustotal.com/openapi/asm-attack-surface-management.json
- group: docs
  title: GTI DTM — Digital Threat Monitoring
  type: OpenAPI
  url: https://gtidocs.virustotal.com/openapi/dtm-digital-threat-monitoring.json
- group: build
  title: Python SDK (vt-py)
  type: SDKs
  url: https://github.com/VirusTotal/vt-py
- group: build
  title: Go SDK (vt-go)
  type: SDKs
  url: https://github.com/VirusTotal/vt-go
- group: build
  title: Graph API Python (vt-graph-api)
  type: SDKs
  url: https://github.com/VirusTotal/vt-graph-api
- group: build
  title: vt-cli — Official VirusTotal Command Line Interface (Go)
  type: CLI
  url: https://github.com/VirusTotal/vt-cli
- group: build
  title: MCP Server (BurtTheCoder/mcp-virustotal — community)
  type: Tools
  url: https://github.com/BurtTheCoder/mcp-virustotal
- group: build
  title: MCP Server (alephnan/MCP-VirusTotal — community)
  type: Tools
  url: https://github.com/alephnan/MCP-VirusTotal
- group: build
  title: MCP Server (barvhaim/virustotal-mcp-server — community, Python)
  type: Tools
  url: https://github.com/barvhaim/virustotal-mcp-server
- group: build
  title: YARA (the pattern matching swiss knife)
  type: Tools
  url: https://github.com/VirusTotal/yara
- group: build
  title: YARA-X (Rust rewrite of YARA)
  type: Tools
  url: https://github.com/VirusTotal/yara-x
- group: build
  title: yara-python (Python interface for YARA)
  type: Tools
  url: https://github.com/VirusTotal/yara-python
- group: build
  title: yara-x-benchmarks
  type: Tools
  url: https://github.com/VirusTotal/yara-x-benchmarks
- group: build
  title: go-yara (Go bindings for YARA)
  type: Tools
  url: https://github.com/VirusTotal/go-yara
- group: build
  title: protoc-gen-yara (YARA modules from protobufs)
  type: Tools
  url: https://github.com/VirusTotal/protoc-gen-yara
- group: build
  title: CAPEv2 (Malware Configuration And Payload Extraction)
  type: Tools
  url: https://github.com/VirusTotal/CAPEv2
- group: build
  title: vt-ida-plugin (Official VirusTotal plugin for IDA Pro)
  type: Tools
  url: https://github.com/VirusTotal/vt-ida-plugin
- group: build
  title: vt-windows-event-stream
  type: Tools
  url: https://github.com/VirusTotal/vt-windows-event-stream
- group: build
  title: qt-virustotal-uploader (Qt desktop uploader)
  type: Tools
  url: https://github.com/VirusTotal/qt-virustotal-uploader
- group: build
  title: GTI Integration — Microsoft Defender
  type: Integrations
  url: https://github.com/VirusTotal/gti-Microsoft-Defender
- group: build
  title: GTI Integration — AWS GuardDuty
  type: Integrations
  url: https://github.com/VirusTotal/gti-aws-GuardDuty
- group: build
  title: GTI Integration — Google Secops SIEM
  type: Integrations
  url: https://github.com/VirusTotal/gti-google-secops-siem
- group: build
  title: GTI Integration — MISP connector
  type: Integrations
  url: https://github.com/VirusTotal/gti-misp-connector
- group: build
  title: GTI SOAR Playbooks
  type: Integrations
  url: https://github.com/VirusTotal/gti-soar-playbooks
- group: build
  title: GTI Integrations — User Guides
  type: Integrations
  url: https://github.com/VirusTotal/GTI-Integrations-UserGuides
- group: learn
  title: GTI Developer Kit (example integration code)
  type: Tutorials
  url: https://github.com/VirusTotal/gti-dev-kit
- group: commercial
  href: https://artifacts.apis.io/virustotal/plans/virustotal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/virustotal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/virustotal/rate-limits/virustotal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/virustotal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/virustotal/finops/virustotal-finops.yml
  title: ''
  type: FinOps
  url: finops/virustotal-finops.yml
- group: design
  href: https://artifacts.apis.io/virustotal/rules/virustotal-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/virustotal-rules.yml
- group: design
  href: https://artifacts.apis.io/virustotal/vocabulary/virustotal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/virustotal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/virustotal/json-ld/virustotal-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/virustotal-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/virustotal/virustotal-mcp
created: '2026-05-28'
description: 'VirusTotal — the Google-owned (since 2012) threat intelligence platform that aggregates anti-malware engines and URL scanners to analyse files, URLs, IP addresses, and domains. The v3 API surfaces seven major areas: Access Control, IoC Feeds, IoC Investigation, Private Scanning, Threat Graphs, Threat Landscape & Vulnerability Intelligence, and YARA Hunting (Livehunt, Retrohunt, IoC Stream). Now also branded "Google Threat Intelligence" (GTI) for Enterprise customers, integrating Mandiant intelligence, Digital Threat Monitoring (DTM), and Attack Surface Management (ASM).'
examples:
- key_count: 5
  name: VirusTotal Analysis Object Example
  slug: virustotal-analysis-object-example
- key_count: 5
  name: VirusTotal Attack Tactic Object Example
  slug: virustotal-attack-tactic-object-example
- key_count: 5
  name: VirusTotal Attack Technique Object Example
  slug: virustotal-attack-technique-object-example
- key_count: 5
  name: VirusTotal Collection Object Example
  slug: virustotal-collection-object-example
- key_count: 5
  name: VirusTotal Comment Object Example
  slug: virustotal-comment-object-example
- key_count: 5
  name: VirusTotal Domain Object Example
  slug: virustotal-domain-object-example
- key_count: 5
  name: VirusTotal File Behaviour Object Example
  slug: virustotal-file-behaviour-object-example
- key_count: 5
  name: VirusTotal File Object Example
  slug: virustotal-file-object-example
- key_count: 5
  name: VirusTotal Graph Object Example
  slug: virustotal-graph-object-example
- key_count: 5
  name: VirusTotal Group Object Example
  slug: virustotal-group-object-example
- key_count: 5
  name: VirusTotal Ioc Stream Notification Object Example
  slug: virustotal-ioc-stream-notification-object-example
- key_count: 5
  name: VirusTotal Ip Address Object Example
  slug: virustotal-ip-address-object-example
- key_count: 5
  name: VirusTotal Livehunt Ruleset Object Example
  slug: virustotal-livehunt-ruleset-object-example
- key_count: 5
  name: VirusTotal Popular Threat Category Object Example
  slug: virustotal-popular-threat-category-object-example
- key_count: 5
  name: VirusTotal Retrohunt Job Object Example
  slug: virustotal-retrohunt-job-object-example
- key_count: 5
  name: VirusTotal Url Object Example
  slug: virustotal-url-object-example
- key_count: 5
  name: VirusTotal User Object Example
  slug: virustotal-user-object-example
- key_count: 5
  name: VirusTotal Vote Object Example
  slug: virustotal-vote-object-example
- key_count: 5
  name: VirusTotal Yara Rule Object Example
  slug: virustotal-yara-rule-object-example
finops:
- has_sources: true
  method: generated
  name: VirusTotal Finops
  primary_unit: ''
  service_category: Threat Intelligence
  slug: virustotal-finops
  template: false
image: https://www.virustotal.com/gui/images/vt-logo.svg
json_schemas:
- name: Alert
  property_count: 35
  slug: virustotal-alert
- name: AnalysisObject
  property_count: 5
  slug: virustotal-analysis-object
- name: AttackTacticObject
  property_count: 5
  slug: virustotal-attack-tactic-object
- name: AttackTechniqueObject
  property_count: 5
  slug: virustotal-attack-technique-object
- name: CollectionObject
  property_count: 5
  slug: virustotal-collection-object
- name: CommentObject
  property_count: 5
  slug: virustotal-comment-object
- name: DataEnvelope
  property_count: 3
  slug: virustotal-data-envelope
- name: Raw Source Document
  property_count: 5
  slug: virustotal-doc
- name: Document Search Response
  property_count: 3
  slug: virustotal-doc-search-response
- name: DomainObject
  property_count: 5
  slug: virustotal-domain-object
- name: Email Setting
  property_count: 7
  slug: virustotal-email-setting
- name: FileBehaviourObject
  property_count: 5
  slug: virustotal-file-behaviour-object
- name: FileObject
  property_count: 5
  slug: virustotal-file-object
- name: GraphObject
  property_count: 5
  slug: virustotal-graph-object
- name: GroupObject
  property_count: 5
  slug: virustotal-group-object
- name: IocStreamNotificationObject
  property_count: 5
  slug: virustotal-ioc-stream-notification-object
- name: IpAddressObject
  property_count: 5
  slug: virustotal-ip-address-object
- name: LivehuntRulesetObject
  property_count: 5
  slug: virustotal-livehunt-ruleset-object
- name: Monitor
  property_count: 16
  slug: virustotal-monitor
- name: PopularThreatCategoryObject
  property_count: 5
  slug: virustotal-popular-threat-category-object
- name: RetrohuntJobObject
  property_count: 5
  slug: virustotal-retrohunt-job-object
- name: UrlObject
  property_count: 5
  slug: virustotal-url-object
- name: UserObject
  property_count: 5
  slug: virustotal-user-object
- name: Verifeid Domain
  property_count: 14
  slug: virustotal-verified-domain
- name: VoteObject
  property_count: 5
  slug: virustotal-vote-object
- name: YaraRuleObject
  property_count: 5
  slug: virustotal-yara-rule-object
json_structures:
- name: VirusTotal Analysis Object Structure
  property_count: 5
  slug: virustotal-analysis-object-structure
- name: VirusTotal Attack Tactic Object Structure
  property_count: 5
  slug: virustotal-attack-tactic-object-structure
- name: VirusTotal Attack Technique Object Structure
  property_count: 5
  slug: virustotal-attack-technique-object-structure
- name: VirusTotal Collection Object Structure
  property_count: 5
  slug: virustotal-collection-object-structure
- name: VirusTotal Comment Object Structure
  property_count: 5
  slug: virustotal-comment-object-structure
- name: VirusTotal Domain Object Structure
  property_count: 5
  slug: virustotal-domain-object-structure
- name: VirusTotal File Behaviour Object Structure
  property_count: 5
  slug: virustotal-file-behaviour-object-structure
- name: VirusTotal File Object Structure
  property_count: 5
  slug: virustotal-file-object-structure
- name: VirusTotal Graph Object Structure
  property_count: 5
  slug: virustotal-graph-object-structure
- name: VirusTotal Group Object Structure
  property_count: 5
  slug: virustotal-group-object-structure
- name: VirusTotal Ioc Stream Notification Object Structure
  property_count: 5
  slug: virustotal-ioc-stream-notification-object-structure
- name: VirusTotal Ip Address Object Structure
  property_count: 5
  slug: virustotal-ip-address-object-structure
- name: VirusTotal Livehunt Ruleset Object Structure
  property_count: 5
  slug: virustotal-livehunt-ruleset-object-structure
- name: VirusTotal Popular Threat Category Object Structure
  property_count: 5
  slug: virustotal-popular-threat-category-object-structure
- name: VirusTotal Retrohunt Job Object Structure
  property_count: 5
  slug: virustotal-retrohunt-job-object-structure
- name: VirusTotal Url Object Structure
  property_count: 5
  slug: virustotal-url-object-structure
- name: VirusTotal User Object Structure
  property_count: 5
  slug: virustotal-user-object-structure
- name: VirusTotal Vote Object Structure
  property_count: 5
  slug: virustotal-vote-object-structure
- name: VirusTotal Yara Rule Object Structure
  property_count: 5
  slug: virustotal-yara-rule-object-structure
jsonld:
- class_count: 30
  name: Virustotal Context
  property_count: 156
  slug: virustotal-context
layout: provider
mcp_servers:
- description: Remote MCP server at gtidocs.virustotal.com.
  name: VirusTotal MCP Server
  slug: virustotal-mcp-yml
modified: '2026-05-29'
name: VirusTotal
nav: Providers
network: true
overview: 'VirusTotal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Access Control - Group Management API, Access Control - Quota Management API, Access Control - Service Account Management API, and 38 more. Tagged areas include Anti Malware, Threat Intelligence, Security, File Analysis, and URL Analysis.


  The VirusTotal catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  VirusTotal''s developer surface includes API reference, getting-started guide, authentication, documentation, engineering blog, CLI, tooling, and 52 more developer resources.'
plans:
- name: VirusTotal Plans Pricing
  plan_count: 3
  slug: virustotal-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 10
  name: VirusTotal Rate Limits
  slug: virustotal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: VirusTotal — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: virustotal-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: VirusTotal API Rules
  rule_count: 40
  severity_counts:
    error: 15
    hint: 0
    info: 6
    warn: 19
  slug: virustotal-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.26
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.4
    catalog_earned_first_party: 0.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 6.4
    contract_governance: 45.5
    contract_quality: 77.0
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 11.9
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/virustotal/virustotal-2026-06-20T201042.png
security:
- kind: authentication
  name: VirusTotal Authentication
  slug: virustotal-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: VirusTotal Domain Security
  slug: virustotal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: virustotal-create-and-view-graph
  slug: virustotal-create-and-view-graph
  url: https://artifacts.apis.io/virustotal/skills/virustotal-create-and-view-graph.md
- name: virustotal-ioc-investigation-domains-resolutions
  slug: virustotal-ioc-investigation-domains-resolutions
  url: https://artifacts.apis.io/virustotal/skills/virustotal-ioc-investigation-domains-resolutions.md
- name: virustotal-ioc-investigation-files
  slug: virustotal-ioc-investigation-files
  url: https://artifacts.apis.io/virustotal/skills/virustotal-ioc-investigation-files.md
- name: virustotal-ioc-investigation-ip-addresses
  slug: virustotal-ioc-investigation-ip-addresses
  url: https://artifacts.apis.io/virustotal/skills/virustotal-ioc-investigation-ip-addresses.md
- name: virustotal-ioc-investigation-urls
  slug: virustotal-ioc-investigation-urls
  url: https://artifacts.apis.io/virustotal/skills/virustotal-ioc-investigation-urls.md
slug: virustotal
tags:
- Anti Malware
- Threat Intelligence
- Security
- File Analysis
- URL Analysis
- YARA
- IOC
- Sandbox
- MITRE ATT&CK
- Google Cloud
website: https://www.virustotal.com
---
