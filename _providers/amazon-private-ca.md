---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 4
  name: Amazon Private CA Agentic Access
  operation_count: 55
  slug: amazon-private-ca-agentic-access
  summary_line: 55 operations · 33 acting · 4 human-in-the-loop
api_count: 8
apis:
- baseURL: https://acm-pca.{region}.amazonaws.com
  baseurl_source: declared
  description: The AWS Certificate Manager Private Certificate Authority API from Amazon Private CA — 23 operation(s) for aws certificate manager private certificate authority.
  name: Amazon Private CA AWS Certificate Manager Private Certificate Authority API
  phrasing_intents:
  - id: CreateCertificateAuthority
    intent: Create a private CA
    question: How do I create a root or subordinate private certificate authority?
  - id: DeleteCertificateAuthority
    intent: Delete a private CA
    question: How do I delete a private certificate authority I no longer need?
  - id: DescribeCertificateAuthority
    intent: Describe a private CA
    question: What is the status of my private certificate authority?
  - id: ListCertificateAuthorities
    intent: List private CAs
    question: Which private certificate authorities have I created?
  - id: RestoreCertificateAuthority
    intent: Restore a deleted private CA
    question: How do I bring back a private CA that I deleted by mistake?
  - id: TagCertificateAuthority
    intent: Tag a private CA
    question: How do I label a private certificate authority for cost tracking?
  - id: UntagCertificateAuthority
    intent: Remove tags from a private CA
    question: How do I remove a tag from a private certificate authority?
  - id: UpdateCertificateAuthority
    intent: Update a private CA's status or revocation config
    question: How do I disable a private certificate authority?
  phrasing_ops: 23
  slug: amazon-private-ca-aws-certificate-manager-private-certificate-authority-api
- baseURL: https://pca-connector-ad.{region}.amazonaws.com
  baseurl_source: declared
  description: The Private Ca Accesscontrolentries API from Amazon Private CA — 2 operation(s) for private ca accesscontrolentries.
  name: Amazon Private CA Private Ca Accesscontrolentries API
  phrasing_intents:
  - id: CreateTemplateGroupAccessControlEntry
    intent: Allow or deny a group on a template
    question: How do I let an Active Directory group enroll with a template?
  - id: ListTemplateGroupAccessControlEntries
    intent: List a template's group access control entries
    question: Which Active Directory groups are allowed or denied access to a template?
  - id: GetTemplateGroupAccessControlEntry
    intent: Get a template group access control entry
    question: What access rights does a specific group have on a template?
  - id: UpdateTemplateGroupAccessControlEntry
    intent: Change a template group access control entry
    question: Can I change the access rights of a group on a template?
  - id: DeleteTemplateGroupAccessControlEntry
    intent: Remove a group access control entry
    question: How do I revoke a group's access to a template?
  phrasing_ops: 5
  slug: amazon-private-ca-accesscontrolentries-api
- baseURL: https://pca-connector-ad.{region}.amazonaws.com
  baseurl_source: declared
  description: The Private Ca Connectors API from Amazon Private CA — 2 operation(s) for private ca connectors.
  name: Amazon Private CA Private Ca Connectors API
  phrasing_intents:
  - id: CreateConnector
    intent: Create an AD connector for private CA
    question: How do I connect my private CA to an Active Directory?
  - id: ListConnectors
    intent: List Active Directory connectors
    question: Which connectors have I created between my private CA and Active Directory?
  - id: GetConnector
    intent: Get an Active Directory connector
    question: What directory and VPC settings does a connector use?
  - id: DeleteConnector
    intent: Delete an Active Directory connector
    question: How do I remove a directory connector I created for Private CA?
  phrasing_ops: 4
  slug: amazon-private-ca-connectors-api
- baseURL: https://pca-connector-ad.{region}.amazonaws.com
  baseurl_source: declared
  description: The Private Ca Directoryregistrations API from Amazon Private CA — 2 operation(s) for private ca directoryregistrations.
  name: Amazon Private CA Private Ca Directoryregistrations API
  phrasing_intents:
  - id: CreateDirectoryRegistration
    intent: Register an Active Directory connection
    question: How do I connect Private CA to my Active Directory?
  - id: ListDirectoryRegistrations
    intent: List directory registrations
    question: Which Active Directory connections have I registered with Private CA?
  - id: GetDirectoryRegistration
    intent: Get a directory registration
    question: What state is a directory registration in?
  - id: DeleteDirectoryRegistration
    intent: Delete a directory registration
    question: How do I deauthorize Private CA from an Active Directory?
  phrasing_ops: 4
  slug: amazon-private-ca-directoryregistrations-api
- baseURL: https://pca-connector-scep.{region}.amazonaws.com
  baseurl_source: declared
  description: The Private Ca Operations API from Amazon Private CA — 5 operation(s) for private ca operations.
  name: Amazon Private CA Private Ca Operations API
  phrasing_intents:
  - id: IssueCertificate
    intent: Issue a certificate from a private CA
    question: How do I issue a client certificate from my private certificate authority?
  - id: GetChallengePassword
    intent: Get a connector challenge password
    question: What is the challenge password for a SCEP connector challenge?
  - id: CreateChallenge
    intent: Create a challenge password for a connector
    question: How do I generate a challenge password for a SCEP connector?
  - id: DeleteChallenge
    intent: Delete a connector challenge password
    question: How do I revoke a challenge password for a SCEP connector?
  - id: GetChallengeMetadata
    intent: Get a connector challenge password's metadata
    question: When does a connector challenge password expire?
  - id: ListChallengeMetadata
    intent: List challenge passwords for a connector
    question: Which challenge passwords exist for a SCEP connector?
  phrasing_ops: 6
  slug: amazon-private-ca-operations-api
- baseURL: https://pca-connector-ad.{region}.amazonaws.com
  baseurl_source: declared
  description: The Private Ca Serviceprincipalnames API from Amazon Private CA — 2 operation(s) for private ca serviceprincipalnames.
  name: Amazon Private CA Private Ca Serviceprincipalnames API
  phrasing_intents:
  - id: CreateServicePrincipalName
    intent: Create a service principal name for a connector
    question: How do I register a Kerberos service principal name for an AD connector?
  - id: GetServicePrincipalName
    intent: Get a connector's service principal name
    question: Which service principal name does my AD connector use to authenticate?
  - id: DeleteServicePrincipalName
    intent: Delete a connector's service principal name
    question: How do I remove the service principal name a connector uses to authenticate?
  - id: ListServicePrincipalNames
    intent: List a directory registration's service principal names
    question: Which connectors have service principal names registered for a directory registration?
  phrasing_ops: 4
  slug: amazon-private-ca-serviceprincipalnames-api
- baseURL: https://pca-connector-ad.{region}.amazonaws.com
  baseurl_source: declared
  description: The Private Ca Tags API from Amazon Private CA — 1 operation(s) for private ca tags.
  name: Amazon Private CA Private Ca Tags API
  phrasing_intents:
  - id: ListTags
    intent: List tags on a private CA
    question: Which tags are attached to my private certificate authority?
  - id: ListTagsForResource
    intent: List tags on any resource
    question: What tags are on a given resource?
  - id: TagResource
    intent: Add tags to a resource
    question: How do I tag a private CA so I can organize it?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove tags from a private CA?
  phrasing_ops: 4
  slug: amazon-private-ca-tags-api
- baseURL: https://pca-connector-ad.{region}.amazonaws.com
  baseurl_source: declared
  description: The Private Ca Templates API from Amazon Private CA — 2 operation(s) for private ca templates.
  name: Amazon Private CA Private Ca Templates API
  phrasing_intents:
  - id: CreateTemplate
    intent: Create a certificate template for a connector
    question: How do I create a certificate template that Active Directory groups can enroll with?
  - id: ListTemplates
    intent: List certificate templates for a connector
    question: Which certificate templates are configured for my private CA connector?
  - id: GetTemplate
    intent: Get a certificate template
    question: What definition does a specific certificate template use?
  - id: UpdateTemplate
    intent: Update a certificate template
    question: How do I change the certificate template definition after creating it?
  - id: DeleteTemplate
    intent: Delete a certificate template
    question: Does deleting a certificate template revoke the certificates it issued?
  phrasing_ops: 5
  slug: amazon-private-ca-templates-api
artifact_total: 337
collections:
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-createcertificateauthority-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthorityAuditReport API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-createcertificateauthorityauditreport-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreatePermission API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-createpermission-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DeleteCertificateAuthority API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-deletecertificateauthority-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DeletePermission API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-deletepermission-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DeletePolicy API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-deletepolicy-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DescribeCertificateAuthority API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-describecertificateauthority-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DescribeCertificateAuthorityAuditReport API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-describecertificateauthorityauditreport-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.GetCertificate API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-getcertificate-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.GetCertificateAuthorityCertificate API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-getcertificateauthoritycertificate-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.GetCertificateAuthorityCsr API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-getcertificateauthoritycsr-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.GetPolicy API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-getpolicy-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.ImportCertificateAuthorityCertificate API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-importcertificateauthoritycertificate-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.IssueCertificate API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-issuecertificate-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.ListCertificateAuthorities API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-listcertificateauthorities-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.ListPermissions API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-listpermissions-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.ListTags API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-listtags-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.PutPolicy API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-putpolicy-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.RestoreCertificateAuthority API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-restorecertificateauthority-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.RevokeCertificate API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-revokecertificate-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.TagCertificateAuthority API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-tagcertificateauthority-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.UntagCertificateAuthority API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-untagcertificateauthority-api
- collection_type: postman
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.UpdateCertificateAuthority API'
  slug: postman-amazon-private-ca-x-amz-target-acmprivateca-updatecertificateauthority-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-createcertificateauthority-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthorityAuditReport API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-createcertificateauthorityauditreport-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreatePermission API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-createpermission-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DeleteCertificateAuthority API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-deletecertificateauthority-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DeletePermission API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-deletepermission-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DeletePolicy API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-deletepolicy-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DescribeCertificateAuthority API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-describecertificateauthority-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.DescribeCertificateAuthorityAuditReport API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-describecertificateauthorityauditreport-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.GetCertificate API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-getcertificate-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.GetCertificateAuthorityCertificate API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-getcertificateauthoritycertificate-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.GetCertificateAuthorityCsr API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-getcertificateauthoritycsr-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.GetPolicy API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-getpolicy-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.ImportCertificateAuthorityCertificate API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-importcertificateauthoritycertificate-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.IssueCertificate API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-issuecertificate-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.ListCertificateAuthorities API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-listcertificateauthorities-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.ListPermissions API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-listpermissions-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.ListTags API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-listtags-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.PutPolicy API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-putpolicy-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.RestoreCertificateAuthority API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-restorecertificateauthority-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.RevokeCertificate API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-revokecertificate-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.TagCertificateAuthority API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-tagcertificateauthority-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.UntagCertificateAuthority API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-untagcertificateauthority-api
- collection_type: open
  name: 'AWS Certificate Manager Private Certificate Authority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.CreateCertificateAuthority #X Amz Target=ACMPrivateCA.UpdateCertificateAuthority API'
  slug: open-amazon-private-ca-x-amz-target-acmprivateca-updatecertificateauthority-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/rules/amazon-private-ca-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-private-ca-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/rules/amazon-private-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-private-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/rules/amazon-private-ca-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-private-ca-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/vocabulary/amazon-private-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-private-ca-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-private-ca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/data-model/amazon-private-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-private-ca-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/cli/amazon-private-ca-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-private-ca-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/conventions/amazon-private-ca-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-private-ca-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/conventions/amazon-private-ca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-private-ca-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/lifecycle/amazon-private-ca-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-private-ca-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/errors/amazon-private-ca-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-private-ca-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/errors/amazon-private-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-private-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/conformance/amazon-private-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-private-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-private-ca/llms/amazon-private-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-private-ca-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-private-ca/well-known/amazon-private-ca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-private-ca-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-private-ca/well-known/amazon-private-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-private-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-private-ca/hosts/amazon-private-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-private-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-private-ca/vendors/amazon-private-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-private-ca-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/packages/amazon-private-ca-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-private-ca-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/packages/amazon-private-ca-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-private-ca-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/acm-pca/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-private-ca/plans/amazon-private-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-private-ca-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-private-ca/rate-limits/amazon-private-ca-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-private-ca-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-private-ca/finops/amazon-private-ca-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-private-ca-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-private-ca/capabilities/amazon-private-ca-capability-edges.yml
  title: Amazon Private CA Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-private-ca-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/private-ca/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-private-ca/overview
- group: agent
  href: https://artifacts.apis.io/amazon-private-ca/agentic-access/amazon-private-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-private-ca-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-private-ca/security/amazon-private-ca-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-private-ca-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-private-ca/security/amazon-private-ca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-private-ca-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-private-ca/security/amazon-private-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-private-ca-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-private-ca/authentication/amazon-private-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-private-ca-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/private-ca/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/privateca/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/acm-pca/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/rules/amazon-private-ca-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-private-ca-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/vocabulary/amazon-private-ca-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-private-ca-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-ld/amazon-private-ca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-private-ca-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-access-description-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-access-description-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-access-method-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-access-method-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-access-method-type-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-access-method-type-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-action-type-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-action-type-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-api-passthrough-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-api-passthrough-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-asn1subject-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-asn1subject-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-audit-report-response-format-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-audit-report-response-format-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-audit-report-status-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-audit-report-status-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-certificate-authority-configuration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-certificate-authority-configuration-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-certificate-authority-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-certificate-authority-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-certificate-authority-status-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-certificate-authority-status-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-certificate-authority-type-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-certificate-authority-type-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-certificate-authority-usage-mode-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-certificate-authority-usage-mode-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-create-certificate-authority-audit-report-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-create-certificate-authority-audit-report-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-create-certificate-authority-audit-report-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-create-certificate-authority-audit-report-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-create-certificate-authority-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-create-certificate-authority-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-create-certificate-authority-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-create-certificate-authority-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-create-permission-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-create-permission-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-crl-configuration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-crl-configuration-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-csr-extensions-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-csr-extensions-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-custom-attribute-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-custom-attribute-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-custom-extension-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-custom-extension-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-delete-certificate-authority-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-delete-certificate-authority-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-delete-permission-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-delete-permission-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-delete-policy-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-delete-policy-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-describe-certificate-authority-audit-report-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-describe-certificate-authority-audit-report-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-describe-certificate-authority-audit-report-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-describe-certificate-authority-audit-report-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-describe-certificate-authority-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-describe-certificate-authority-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-describe-certificate-authority-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-describe-certificate-authority-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-edi-party-name-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-edi-party-name-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-extended-key-usage-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-extended-key-usage-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-extended-key-usage-type-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-extended-key-usage-type-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-extensions-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-extensions-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-failure-reason-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-failure-reason-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-general-name-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-general-name-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-get-certificate-authority-certificate-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-get-certificate-authority-certificate-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-get-certificate-authority-certificate-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-get-certificate-authority-certificate-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-get-certificate-authority-csr-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-get-certificate-authority-csr-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-get-certificate-authority-csr-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-get-certificate-authority-csr-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-get-certificate-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-get-certificate-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-get-certificate-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-get-certificate-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-get-policy-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-get-policy-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-get-policy-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-get-policy-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-import-certificate-authority-certificate-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-import-certificate-authority-certificate-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-issue-certificate-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-issue-certificate-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-issue-certificate-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-issue-certificate-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-key-algorithm-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-key-algorithm-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-key-storage-security-standard-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-key-storage-security-standard-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-key-usage-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-key-usage-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-list-certificate-authorities-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-list-certificate-authorities-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-list-certificate-authorities-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-list-certificate-authorities-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-list-permissions-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-list-permissions-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-list-permissions-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-list-permissions-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-list-tags-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-list-tags-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-list-tags-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-list-tags-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-ocsp-configuration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-ocsp-configuration-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-other-name-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-other-name-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-permission-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-permission-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-policy-information-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-policy-information-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-policy-qualifier-id-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-policy-qualifier-id-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-policy-qualifier-info-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-policy-qualifier-info-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-put-policy-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-put-policy-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-qualifier-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-qualifier-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-resource-owner-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-resource-owner-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-restore-certificate-authority-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-restore-certificate-authority-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-revocation-configuration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-revocation-configuration-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-revocation-reason-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-revocation-reason-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-revoke-certificate-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-revoke-certificate-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-s3object-acl-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-s3object-acl-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-signing-algorithm-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-signing-algorithm-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-tag-certificate-authority-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-tag-certificate-authority-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-tag-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-tag-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-untag-certificate-authority-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-untag-certificate-authority-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-update-certificate-authority-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-update-certificate-authority-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-validity-period-type-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-validity-period-type-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/json-schema/amazon-private-ca-validity-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-private-ca-validity-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-access-description-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-access-description-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-access-method-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-access-method-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-access-method-type-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-access-method-type-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-action-type-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-action-type-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-api-passthrough-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-api-passthrough-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-asn1subject-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-asn1subject-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-audit-report-response-format-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-audit-report-response-format-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-audit-report-status-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-audit-report-status-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-certificate-authority-configuration-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-certificate-authority-configuration-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-certificate-authority-status-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-certificate-authority-status-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-certificate-authority-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-certificate-authority-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-certificate-authority-type-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-certificate-authority-type-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-certificate-authority-usage-mode-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-certificate-authority-usage-mode-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-create-certificate-authority-audit-report-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-create-certificate-authority-audit-report-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-create-certificate-authority-audit-report-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-create-certificate-authority-audit-report-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-create-certificate-authority-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-create-certificate-authority-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-create-certificate-authority-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-create-certificate-authority-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-create-permission-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-create-permission-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-crl-configuration-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-crl-configuration-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-csr-extensions-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-csr-extensions-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-custom-attribute-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-custom-attribute-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-custom-extension-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-custom-extension-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-delete-certificate-authority-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-delete-certificate-authority-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-delete-permission-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-delete-permission-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-delete-policy-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-delete-policy-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-describe-certificate-authority-audit-report-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-describe-certificate-authority-audit-report-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-describe-certificate-authority-audit-report-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-describe-certificate-authority-audit-report-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-describe-certificate-authority-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-describe-certificate-authority-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-describe-certificate-authority-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-describe-certificate-authority-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-edi-party-name-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-edi-party-name-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-extended-key-usage-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-extended-key-usage-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-extended-key-usage-type-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-extended-key-usage-type-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-extensions-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-extensions-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-failure-reason-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-failure-reason-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-general-name-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-general-name-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-get-certificate-authority-certificate-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-get-certificate-authority-certificate-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-get-certificate-authority-certificate-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-get-certificate-authority-certificate-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-get-certificate-authority-csr-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-get-certificate-authority-csr-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-get-certificate-authority-csr-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-get-certificate-authority-csr-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-get-certificate-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-get-certificate-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-get-certificate-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-get-certificate-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-get-policy-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-get-policy-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-get-policy-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-get-policy-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-import-certificate-authority-certificate-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-import-certificate-authority-certificate-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-issue-certificate-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-issue-certificate-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-issue-certificate-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-issue-certificate-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-key-algorithm-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-key-algorithm-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-key-storage-security-standard-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-key-storage-security-standard-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-key-usage-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-key-usage-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-list-certificate-authorities-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-list-certificate-authorities-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-list-certificate-authorities-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-list-certificate-authorities-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-list-permissions-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-list-permissions-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-list-permissions-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-list-permissions-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-list-tags-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-list-tags-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-list-tags-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-list-tags-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-ocsp-configuration-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-ocsp-configuration-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-other-name-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-other-name-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-permission-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-permission-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-policy-information-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-policy-information-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-policy-qualifier-id-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-policy-qualifier-id-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-policy-qualifier-info-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-policy-qualifier-info-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-put-policy-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-put-policy-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-qualifier-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-qualifier-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-resource-owner-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-resource-owner-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-restore-certificate-authority-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-restore-certificate-authority-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-revocation-configuration-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-revocation-configuration-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-revocation-reason-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-revocation-reason-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-revoke-certificate-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-revoke-certificate-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-s3object-acl-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-s3object-acl-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-signing-algorithm-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-signing-algorithm-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-tag-certificate-authority-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-tag-certificate-authority-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-tag-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-tag-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-untag-certificate-authority-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-untag-certificate-authority-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-update-certificate-authority-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-update-certificate-authority-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-validity-period-type-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-validity-period-type-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-private-ca/json-structure/amazon-private-ca-validity-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-private-ca-validity-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-access-description-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-access-description-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-access-method-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-access-method-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-api-passthrough-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-api-passthrough-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-asn1subject-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-asn1subject-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-certificate-authority-configuration-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-certificate-authority-configuration-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-certificate-authority-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-certificate-authority-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-create-certificate-authority-audit-report-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-create-certificate-authority-audit-report-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-create-certificate-authority-audit-report-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-create-certificate-authority-audit-report-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-create-certificate-authority-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-create-certificate-authority-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-create-certificate-authority-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-create-certificate-authority-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-create-permission-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-create-permission-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-crl-configuration-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-crl-configuration-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-csr-extensions-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-csr-extensions-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-custom-attribute-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-custom-attribute-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-custom-extension-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-custom-extension-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-delete-certificate-authority-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-delete-certificate-authority-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-delete-permission-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-delete-permission-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-delete-policy-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-delete-policy-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-describe-certificate-authority-audit-report-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-describe-certificate-authority-audit-report-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-describe-certificate-authority-audit-report-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-describe-certificate-authority-audit-report-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-describe-certificate-authority-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-describe-certificate-authority-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-describe-certificate-authority-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-describe-certificate-authority-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-edi-party-name-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-edi-party-name-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-extended-key-usage-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-extended-key-usage-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-extensions-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-extensions-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-general-name-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-general-name-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-get-certificate-authority-certificate-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-get-certificate-authority-certificate-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-get-certificate-authority-certificate-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-get-certificate-authority-certificate-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-get-certificate-authority-csr-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-get-certificate-authority-csr-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-get-certificate-authority-csr-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-get-certificate-authority-csr-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-get-certificate-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-get-certificate-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-get-certificate-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-get-certificate-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-get-policy-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-get-policy-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-get-policy-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-get-policy-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-import-certificate-authority-certificate-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-import-certificate-authority-certificate-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-issue-certificate-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-issue-certificate-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-issue-certificate-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-issue-certificate-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-key-usage-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-key-usage-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-list-certificate-authorities-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-list-certificate-authorities-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-list-certificate-authorities-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-list-certificate-authorities-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-list-permissions-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-list-permissions-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-list-permissions-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-list-permissions-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-list-tags-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-list-tags-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-list-tags-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-list-tags-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-ocsp-configuration-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-ocsp-configuration-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-other-name-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-other-name-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-permission-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-permission-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-policy-information-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-policy-information-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-policy-qualifier-info-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-policy-qualifier-info-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-put-policy-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-put-policy-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-qualifier-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-qualifier-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-restore-certificate-authority-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-restore-certificate-authority-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-revocation-configuration-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-revocation-configuration-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-revoke-certificate-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-revoke-certificate-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-tag-certificate-authority-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-tag-certificate-authority-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-tag-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-tag-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-untag-certificate-authority-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-untag-certificate-authority-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-update-certificate-authority-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-update-certificate-authority-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-private-ca/examples/amazon-private-ca-validity-example.json
  title: ''
  type: Examples
  url: examples/amazon-private-ca-validity-example.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-private-ca/terms/amazon-private-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-private-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-private-ca/privacy/amazon-private-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-private-ca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-private-ca/compliance/amazon-private-ca-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-private-ca-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-private-ca/eligibility/amazon-private-ca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-private-ca-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-private-ca/ai-preferences/amazon-private-ca-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-private-ca-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-private-ca/data-license/amazon-private-ca-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-private-ca-data-license.yml
created: '2026-03-16'
description: AWS Private Certificate Authority (AWS Private CA) is a highly available, fully managed private CA service that helps you easily and securely manage the lifecycle of your private certificates. It allows you to create private CA hierarchies and issue X.509 certificates for your internal resources including TLS certificates for microservices, IoT devices, and user authentication.
examples:
- key_count: 2
  name: Amazon Private CA Access Description Example
  slug: amazon-private-ca-access-description-example
- key_count: 2
  name: Amazon Private CA Access Method Example
  slug: amazon-private-ca-access-method-example
- key_count: 2
  name: Amazon Private CA Api Passthrough Example
  slug: amazon-private-ca-api-passthrough-example
- key_count: 15
  name: Amazon Private CA Asn1Subject Example
  slug: amazon-private-ca-asn1subject-example
- key_count: 4
  name: Amazon Private CA Certificate Authority Configuration Example
  slug: amazon-private-ca-certificate-authority-configuration-example
- key_count: 15
  name: Amazon Private CA Certificate Authority Example
  slug: amazon-private-ca-certificate-authority-example
- key_count: 3
  name: Amazon Private CA Create Certificate Authority Audit Report Request Example
  slug: amazon-private-ca-create-certificate-authority-audit-report-request-example
- key_count: 2
  name: Amazon Private CA Create Certificate Authority Audit Report Response Example
  slug: amazon-private-ca-create-certificate-authority-audit-report-response-example
- key_count: 7
  name: Amazon Private CA Create Certificate Authority Request Example
  slug: amazon-private-ca-create-certificate-authority-request-example
- key_count: 1
  name: Amazon Private CA Create Certificate Authority Response Example
  slug: amazon-private-ca-create-certificate-authority-response-example
- key_count: 4
  name: Amazon Private CA Create Permission Request Example
  slug: amazon-private-ca-create-permission-request-example
- key_count: 5
  name: Amazon Private CA Crl Configuration Example
  slug: amazon-private-ca-crl-configuration-example
- key_count: 2
  name: Amazon Private CA Csr Extensions Example
  slug: amazon-private-ca-csr-extensions-example
- key_count: 2
  name: Amazon Private CA Custom Attribute Example
  slug: amazon-private-ca-custom-attribute-example
- key_count: 3
  name: Amazon Private CA Custom Extension Example
  slug: amazon-private-ca-custom-extension-example
- key_count: 2
  name: Amazon Private CA Delete Certificate Authority Request Example
  slug: amazon-private-ca-delete-certificate-authority-request-example
- key_count: 3
  name: Amazon Private CA Delete Permission Request Example
  slug: amazon-private-ca-delete-permission-request-example
- key_count: 1
  name: Amazon Private CA Delete Policy Request Example
  slug: amazon-private-ca-delete-policy-request-example
- key_count: 2
  name: Amazon Private CA Describe Certificate Authority Audit Report Request Example
  slug: amazon-private-ca-describe-certificate-authority-audit-report-request-example
- key_count: 4
  name: Amazon Private CA Describe Certificate Authority Audit Report Response Example
  slug: amazon-private-ca-describe-certificate-authority-audit-report-response-example
- key_count: 1
  name: Amazon Private CA Describe Certificate Authority Request Example
  slug: amazon-private-ca-describe-certificate-authority-request-example
- key_count: 1
  name: Amazon Private CA Describe Certificate Authority Response Example
  slug: amazon-private-ca-describe-certificate-authority-response-example
- key_count: 2
  name: Amazon Private CA Edi Party Name Example
  slug: amazon-private-ca-edi-party-name-example
- key_count: 2
  name: Amazon Private CA Extended Key Usage Example
  slug: amazon-private-ca-extended-key-usage-example
- key_count: 5
  name: Amazon Private CA Extensions Example
  slug: amazon-private-ca-extensions-example
- key_count: 8
  name: Amazon Private CA General Name Example
  slug: amazon-private-ca-general-name-example
- key_count: 1
  name: Amazon Private CA Get Certificate Authority Certificate Request Example
  slug: amazon-private-ca-get-certificate-authority-certificate-request-example
- key_count: 2
  name: Amazon Private CA Get Certificate Authority Certificate Response Example
  slug: amazon-private-ca-get-certificate-authority-certificate-response-example
- key_count: 1
  name: Amazon Private CA Get Certificate Authority Csr Request Example
  slug: amazon-private-ca-get-certificate-authority-csr-request-example
- key_count: 1
  name: Amazon Private CA Get Certificate Authority Csr Response Example
  slug: amazon-private-ca-get-certificate-authority-csr-response-example
- key_count: 2
  name: Amazon Private CA Get Certificate Request Example
  slug: amazon-private-ca-get-certificate-request-example
- key_count: 2
  name: Amazon Private CA Get Certificate Response Example
  slug: amazon-private-ca-get-certificate-response-example
- key_count: 1
  name: Amazon Private CA Get Policy Request Example
  slug: amazon-private-ca-get-policy-request-example
- key_count: 1
  name: Amazon Private CA Get Policy Response Example
  slug: amazon-private-ca-get-policy-response-example
- key_count: 3
  name: Amazon Private CA Import Certificate Authority Certificate Request Example
  slug: amazon-private-ca-import-certificate-authority-certificate-request-example
- key_count: 8
  name: Amazon Private CA Issue Certificate Request Example
  slug: amazon-private-ca-issue-certificate-request-example
- key_count: 1
  name: Amazon Private CA Issue Certificate Response Example
  slug: amazon-private-ca-issue-certificate-response-example
- key_count: 9
  name: Amazon Private CA Key Usage Example
  slug: amazon-private-ca-key-usage-example
- key_count: 3
  name: Amazon Private CA List Certificate Authorities Request Example
  slug: amazon-private-ca-list-certificate-authorities-request-example
- key_count: 2
  name: Amazon Private CA List Certificate Authorities Response Example
  slug: amazon-private-ca-list-certificate-authorities-response-example
- key_count: 3
  name: Amazon Private CA List Permissions Request Example
  slug: amazon-private-ca-list-permissions-request-example
- key_count: 2
  name: Amazon Private CA List Permissions Response Example
  slug: amazon-private-ca-list-permissions-response-example
- key_count: 3
  name: Amazon Private CA List Tags Request Example
  slug: amazon-private-ca-list-tags-request-example
- key_count: 2
  name: Amazon Private CA List Tags Response Example
  slug: amazon-private-ca-list-tags-response-example
- key_count: 2
  name: Amazon Private CA Ocsp Configuration Example
  slug: amazon-private-ca-ocsp-configuration-example
- key_count: 2
  name: Amazon Private CA Other Name Example
  slug: amazon-private-ca-other-name-example
- key_count: 6
  name: Amazon Private CA Permission Example
  slug: amazon-private-ca-permission-example
- key_count: 2
  name: Amazon Private CA Policy Information Example
  slug: amazon-private-ca-policy-information-example
- key_count: 2
  name: Amazon Private CA Policy Qualifier Info Example
  slug: amazon-private-ca-policy-qualifier-info-example
- key_count: 2
  name: Amazon Private CA Put Policy Request Example
  slug: amazon-private-ca-put-policy-request-example
- key_count: 1
  name: Amazon Private CA Qualifier Example
  slug: amazon-private-ca-qualifier-example
- key_count: 1
  name: Amazon Private CA Restore Certificate Authority Request Example
  slug: amazon-private-ca-restore-certificate-authority-request-example
- key_count: 2
  name: Amazon Private CA Revocation Configuration Example
  slug: amazon-private-ca-revocation-configuration-example
- key_count: 3
  name: Amazon Private CA Revoke Certificate Request Example
  slug: amazon-private-ca-revoke-certificate-request-example
- key_count: 2
  name: Amazon Private CA Tag Certificate Authority Request Example
  slug: amazon-private-ca-tag-certificate-authority-request-example
- key_count: 2
  name: Amazon Private CA Tag Example
  slug: amazon-private-ca-tag-example
- key_count: 2
  name: Amazon Private CA Untag Certificate Authority Request Example
  slug: amazon-private-ca-untag-certificate-authority-request-example
- key_count: 3
  name: Amazon Private CA Update Certificate Authority Request Example
  slug: amazon-private-ca-update-certificate-authority-request-example
- key_count: 2
  name: Amazon Private CA Validity Example
  slug: amazon-private-ca-validity-example
features:
- description: Create root and subordinate CA hierarchies for complete control over your PKI infrastructure.
  name: Private CA Hierarchy
- description: Issue end-entity and CA certificates signed by your private CAs for internal resources.
  name: X.509 Certificate Issuance
- description: Revoke compromised or expired certificates with CRL and OCSP support.
  name: Certificate Revocation
- description: Generate detailed audit reports of all certificate issuance activity stored in S3.
  name: Audit Reports
- description: Issue short-lived certificates to reduce revocation overhead and improve security posture.
  name: Short-Lived Certificates
- description: Use certificate templates to standardize certificate extensions and constraints.
  name: Custom Templates
- description: Control access to CA operations using fine-grained IAM policies and resource-based policies.
  name: IAM Integration
- description: Fully managed, highly available service with automatic failover across AWS Availability Zones.
  name: High Availability
finops:
- has_sources: true
  method: derived
  name: Amazon Private CA Finops
  primary_unit: certificate
  service_category: ''
  slug: amazon-private-ca-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Integrate Private CA with ACM to manage and deploy certificates on AWS services.
  name: AWS Certificate Manager
- description: Use Private CA to provision certificates for IoT devices connecting to AWS IoT Core.
  name: AWS IoT Core
- description: Integrate with cert-manager for automated certificate provisioning in Kubernetes clusters.
  name: Kubernetes
- description: Issue certificates for service mesh and pod-to-pod TLS in EKS clusters.
  name: Amazon EKS
- description: Store and rotate private keys associated with issued certificates.
  name: AWS Secrets Manager
json_schemas:
- name: AccessDescription
  property_count: 2
  slug: amazon-private-ca-access-description
- name: AccessMethod
  property_count: 2
  slug: amazon-private-ca-access-method
- name: AccessMethodType
  property_count: 0
  slug: amazon-private-ca-access-method-type
- name: ActionType
  property_count: 0
  slug: amazon-private-ca-action-type
- name: ApiPassthrough
  property_count: 2
  slug: amazon-private-ca-api-passthrough
- name: ASN1Subject
  property_count: 15
  slug: amazon-private-ca-asn1subject
- name: AuditReportResponseFormat
  property_count: 0
  slug: amazon-private-ca-audit-report-response-format
- name: AuditReportStatus
  property_count: 0
  slug: amazon-private-ca-audit-report-status
- name: CertificateAuthorityConfiguration
  property_count: 4
  slug: amazon-private-ca-certificate-authority-configuration
- name: CertificateAuthority
  property_count: 15
  slug: amazon-private-ca-certificate-authority
- name: CertificateAuthorityStatus
  property_count: 0
  slug: amazon-private-ca-certificate-authority-status
- name: CertificateAuthorityType
  property_count: 0
  slug: amazon-private-ca-certificate-authority-type
- name: CertificateAuthorityUsageMode
  property_count: 0
  slug: amazon-private-ca-certificate-authority-usage-mode
- name: CreateCertificateAuthorityAuditReportRequest
  property_count: 3
  slug: amazon-private-ca-create-certificate-authority-audit-report-request
- name: CreateCertificateAuthorityAuditReportResponse
  property_count: 2
  slug: amazon-private-ca-create-certificate-authority-audit-report-response
- name: CreateCertificateAuthorityRequest
  property_count: 7
  slug: amazon-private-ca-create-certificate-authority-request
- name: CreateCertificateAuthorityResponse
  property_count: 1
  slug: amazon-private-ca-create-certificate-authority-response
- name: CreateChallengeRequest
  property_count: 3
  slug: amazon-private-ca-create-challenge-request
- name: CreateConnectorRequest
  property_count: 5
  slug: amazon-private-ca-create-connector-request
- name: CreateConnectorResponse
  property_count: 1
  slug: amazon-private-ca-create-connector-response
- name: CreateDirectoryRegistrationRequest
  property_count: 3
  slug: amazon-private-ca-create-directory-registration-request
- name: CreateDirectoryRegistrationResponse
  property_count: 1
  slug: amazon-private-ca-create-directory-registration-response
- name: CreatePermissionRequest
  property_count: 4
  slug: amazon-private-ca-create-permission-request
- name: CreateServicePrincipalNameRequest
  property_count: 3
  slug: amazon-private-ca-create-service-principal-name-request
- name: CreateTemplateGroupAccessControlEntryRequest
  property_count: 5
  slug: amazon-private-ca-create-template-group-access-control-entry-request
- name: CreateTemplateRequest
  property_count: 5
  slug: amazon-private-ca-create-template-request
- name: CrlConfiguration
  property_count: 5
  slug: amazon-private-ca-crl-configuration
- name: CsrExtensions
  property_count: 2
  slug: amazon-private-ca-csr-extensions
- name: CustomAttribute
  property_count: 2
  slug: amazon-private-ca-custom-attribute
- name: CustomExtension
  property_count: 3
  slug: amazon-private-ca-custom-extension
- name: DeleteCertificateAuthorityRequest
  property_count: 2
  slug: amazon-private-ca-delete-certificate-authority-request
- name: DeleteChallengeRequest
  property_count: 1
  slug: amazon-private-ca-delete-challenge-request
- name: DeleteConnectorRequest
  property_count: 1
  slug: amazon-private-ca-delete-connector-request
- name: DeleteDirectoryRegistrationRequest
  property_count: 1
  slug: amazon-private-ca-delete-directory-registration-request
- name: DeletePermissionRequest
  property_count: 3
  slug: amazon-private-ca-delete-permission-request
- name: DeletePolicyRequest
  property_count: 1
  slug: amazon-private-ca-delete-policy-request
- name: DeleteServicePrincipalNameRequest
  property_count: 2
  slug: amazon-private-ca-delete-service-principal-name-request
- name: DeleteTemplateGroupAccessControlEntryRequest
  property_count: 2
  slug: amazon-private-ca-delete-template-group-access-control-entry-request
- name: DeleteTemplateRequest
  property_count: 1
  slug: amazon-private-ca-delete-template-request
- name: DescribeCertificateAuthorityAuditReportRequest
  property_count: 2
  slug: amazon-private-ca-describe-certificate-authority-audit-report-request
- name: DescribeCertificateAuthorityAuditReportResponse
  property_count: 4
  slug: amazon-private-ca-describe-certificate-authority-audit-report-response
- name: DescribeCertificateAuthorityRequest
  property_count: 1
  slug: amazon-private-ca-describe-certificate-authority-request
- name: DescribeCertificateAuthorityResponse
  property_count: 1
  slug: amazon-private-ca-describe-certificate-authority-response
- name: EdiPartyName
  property_count: 2
  slug: amazon-private-ca-edi-party-name
- name: ExtendedKeyUsage
  property_count: 2
  slug: amazon-private-ca-extended-key-usage
- name: ExtendedKeyUsageType
  property_count: 0
  slug: amazon-private-ca-extended-key-usage-type
- name: Extensions
  property_count: 5
  slug: amazon-private-ca-extensions
- name: FailureReason
  property_count: 0
  slug: amazon-private-ca-failure-reason
- name: GeneralName
  property_count: 8
  slug: amazon-private-ca-general-name
- name: GetCertificateAuthorityCertificateRequest
  property_count: 1
  slug: amazon-private-ca-get-certificate-authority-certificate-request
- name: GetCertificateAuthorityCertificateResponse
  property_count: 2
  slug: amazon-private-ca-get-certificate-authority-certificate-response
- name: GetCertificateAuthorityCsrRequest
  property_count: 1
  slug: amazon-private-ca-get-certificate-authority-csr-request
- name: GetCertificateAuthorityCsrResponse
  property_count: 1
  slug: amazon-private-ca-get-certificate-authority-csr-response
- name: GetCertificateRequest
  property_count: 2
  slug: amazon-private-ca-get-certificate-request
- name: GetCertificateResponse
  property_count: 2
  slug: amazon-private-ca-get-certificate-response
- name: GetChallengeMetadataRequest
  property_count: 1
  slug: amazon-private-ca-get-challenge-metadata-request
- name: GetChallengePasswordRequest
  property_count: 1
  slug: amazon-private-ca-get-challenge-password-request
- name: GetConnectorRequest
  property_count: 1
  slug: amazon-private-ca-get-connector-request
- name: GetDirectoryRegistrationRequest
  property_count: 1
  slug: amazon-private-ca-get-directory-registration-request
- name: GetPolicyRequest
  property_count: 1
  slug: amazon-private-ca-get-policy-request
- name: GetPolicyResponse
  property_count: 1
  slug: amazon-private-ca-get-policy-response
- name: GetServicePrincipalNameRequest
  property_count: 2
  slug: amazon-private-ca-get-service-principal-name-request
- name: GetServicePrincipalNameResponse
  property_count: 1
  slug: amazon-private-ca-get-service-principal-name-response
- name: GetTemplateGroupAccessControlEntryRequest
  property_count: 2
  slug: amazon-private-ca-get-template-group-access-control-entry-request
- name: GetTemplateRequest
  property_count: 1
  slug: amazon-private-ca-get-template-request
- name: ImportCertificateAuthorityCertificateRequest
  property_count: 3
  slug: amazon-private-ca-import-certificate-authority-certificate-request
- name: IssueCertificateRequest
  property_count: 8
  slug: amazon-private-ca-issue-certificate-request
- name: IssueCertificateResponse
  property_count: 1
  slug: amazon-private-ca-issue-certificate-response
- name: KeyAlgorithm
  property_count: 0
  slug: amazon-private-ca-key-algorithm
- name: KeyStorageSecurityStandard
  property_count: 0
  slug: amazon-private-ca-key-storage-security-standard
- name: KeyUsage
  property_count: 9
  slug: amazon-private-ca-key-usage
- name: ListCertificateAuthoritiesRequest
  property_count: 3
  slug: amazon-private-ca-list-certificate-authorities-request
- name: ListCertificateAuthoritiesResponse
  property_count: 2
  slug: amazon-private-ca-list-certificate-authorities-response
- name: ListChallengeMetadataRequest
  property_count: 3
  slug: amazon-private-ca-list-challenge-metadata-request
- name: ListChallengeMetadataResponse
  property_count: 2
  slug: amazon-private-ca-list-challenge-metadata-response
- name: ListConnectorsRequest
  property_count: 2
  slug: amazon-private-ca-list-connectors-request
- name: ListConnectorsResponse
  property_count: 2
  slug: amazon-private-ca-list-connectors-response
- name: ListDirectoryRegistrationsRequest
  property_count: 2
  slug: amazon-private-ca-list-directory-registrations-request
- name: ListDirectoryRegistrationsResponse
  property_count: 2
  slug: amazon-private-ca-list-directory-registrations-response
- name: ListPermissionsRequest
  property_count: 3
  slug: amazon-private-ca-list-permissions-request
- name: ListPermissionsResponse
  property_count: 2
  slug: amazon-private-ca-list-permissions-response
- name: ListServicePrincipalNamesRequest
  property_count: 3
  slug: amazon-private-ca-list-service-principal-names-request
- name: ListServicePrincipalNamesResponse
  property_count: 2
  slug: amazon-private-ca-list-service-principal-names-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-private-ca-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-private-ca-list-tags-for-resource-response
- name: ListTagsRequest
  property_count: 3
  slug: amazon-private-ca-list-tags-request
- name: ListTagsResponse
  property_count: 2
  slug: amazon-private-ca-list-tags-response
- name: ListTemplateGroupAccessControlEntriesRequest
  property_count: 3
  slug: amazon-private-ca-list-template-group-access-control-entries-request
- name: ListTemplateGroupAccessControlEntriesResponse
  property_count: 2
  slug: amazon-private-ca-list-template-group-access-control-entries-response
- name: ListTemplatesRequest
  property_count: 3
  slug: amazon-private-ca-list-templates-request
- name: ListTemplatesResponse
  property_count: 2
  slug: amazon-private-ca-list-templates-response
- name: OcspConfiguration
  property_count: 2
  slug: amazon-private-ca-ocsp-configuration
- name: OtherName
  property_count: 2
  slug: amazon-private-ca-other-name
- name: Permission
  property_count: 6
  slug: amazon-private-ca-permission
- name: PolicyInformation
  property_count: 2
  slug: amazon-private-ca-policy-information
- name: PolicyQualifierId
  property_count: 0
  slug: amazon-private-ca-policy-qualifier-id
- name: PolicyQualifierInfo
  property_count: 2
  slug: amazon-private-ca-policy-qualifier-info
- name: PutPolicyRequest
  property_count: 2
  slug: amazon-private-ca-put-policy-request
- name: Qualifier
  property_count: 1
  slug: amazon-private-ca-qualifier
- name: ResourceOwner
  property_count: 0
  slug: amazon-private-ca-resource-owner
- name: RestoreCertificateAuthorityRequest
  property_count: 1
  slug: amazon-private-ca-restore-certificate-authority-request
- name: RevocationConfiguration
  property_count: 2
  slug: amazon-private-ca-revocation-configuration
- name: RevocationReason
  property_count: 0
  slug: amazon-private-ca-revocation-reason
- name: RevokeCertificateRequest
  property_count: 3
  slug: amazon-private-ca-revoke-certificate-request
- name: S3ObjectAcl
  property_count: 0
  slug: amazon-private-ca-s3object-acl
- name: SigningAlgorithm
  property_count: 0
  slug: amazon-private-ca-signing-algorithm
- name: TagCertificateAuthorityRequest
  property_count: 2
  slug: amazon-private-ca-tag-certificate-authority-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-private-ca-tag-resource-request
- name: Tag
  property_count: 2
  slug: amazon-private-ca-tag
- name: UntagCertificateAuthorityRequest
  property_count: 2
  slug: amazon-private-ca-untag-certificate-authority-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-private-ca-untag-resource-request
- name: UpdateCertificateAuthorityRequest
  property_count: 3
  slug: amazon-private-ca-update-certificate-authority-request
- name: UpdateTemplateGroupAccessControlEntryRequest
  property_count: 4
  slug: amazon-private-ca-update-template-group-access-control-entry-request
- name: UpdateTemplateRequest
  property_count: 3
  slug: amazon-private-ca-update-template-request
- name: ValidityPeriodType
  property_count: 0
  slug: amazon-private-ca-validity-period-type
- name: Validity
  property_count: 2
  slug: amazon-private-ca-validity
json_structures:
- name: Amazon Private CA Access Description Structure
  property_count: 2
  slug: amazon-private-ca-access-description-structure
- name: Amazon Private CA Access Method Structure
  property_count: 2
  slug: amazon-private-ca-access-method-structure
- name: Amazon Private CA Access Method Type Structure
  property_count: 0
  slug: amazon-private-ca-access-method-type-structure
- name: Amazon Private CA Action Type Structure
  property_count: 0
  slug: amazon-private-ca-action-type-structure
- name: Amazon Private CA Api Passthrough Structure
  property_count: 2
  slug: amazon-private-ca-api-passthrough-structure
- name: Amazon Private CA Asn1Subject Structure
  property_count: 15
  slug: amazon-private-ca-asn1subject-structure
- name: Amazon Private CA Audit Report Response Format Structure
  property_count: 0
  slug: amazon-private-ca-audit-report-response-format-structure
- name: Amazon Private CA Audit Report Status Structure
  property_count: 0
  slug: amazon-private-ca-audit-report-status-structure
- name: Amazon Private CA Certificate Authority Configuration Structure
  property_count: 4
  slug: amazon-private-ca-certificate-authority-configuration-structure
- name: Amazon Private CA Certificate Authority Status Structure
  property_count: 0
  slug: amazon-private-ca-certificate-authority-status-structure
- name: Amazon Private CA Certificate Authority Structure
  property_count: 15
  slug: amazon-private-ca-certificate-authority-structure
- name: Amazon Private CA Certificate Authority Type Structure
  property_count: 0
  slug: amazon-private-ca-certificate-authority-type-structure
- name: Amazon Private CA Certificate Authority Usage Mode Structure
  property_count: 0
  slug: amazon-private-ca-certificate-authority-usage-mode-structure
- name: Amazon Private CA Create Certificate Authority Audit Report Request Structure
  property_count: 3
  slug: amazon-private-ca-create-certificate-authority-audit-report-request-structure
- name: Amazon Private CA Create Certificate Authority Audit Report Response Structure
  property_count: 2
  slug: amazon-private-ca-create-certificate-authority-audit-report-response-structure
- name: Amazon Private CA Create Certificate Authority Request Structure
  property_count: 7
  slug: amazon-private-ca-create-certificate-authority-request-structure
- name: Amazon Private CA Create Certificate Authority Response Structure
  property_count: 1
  slug: amazon-private-ca-create-certificate-authority-response-structure
- name: Amazon Private CA Create Permission Request Structure
  property_count: 4
  slug: amazon-private-ca-create-permission-request-structure
- name: Amazon Private CA Crl Configuration Structure
  property_count: 5
  slug: amazon-private-ca-crl-configuration-structure
- name: Amazon Private CA Csr Extensions Structure
  property_count: 2
  slug: amazon-private-ca-csr-extensions-structure
- name: Amazon Private CA Custom Attribute Structure
  property_count: 2
  slug: amazon-private-ca-custom-attribute-structure
- name: Amazon Private CA Custom Extension Structure
  property_count: 3
  slug: amazon-private-ca-custom-extension-structure
- name: Amazon Private CA Delete Certificate Authority Request Structure
  property_count: 2
  slug: amazon-private-ca-delete-certificate-authority-request-structure
- name: Amazon Private CA Delete Permission Request Structure
  property_count: 3
  slug: amazon-private-ca-delete-permission-request-structure
- name: Amazon Private CA Delete Policy Request Structure
  property_count: 1
  slug: amazon-private-ca-delete-policy-request-structure
- name: Amazon Private CA Describe Certificate Authority Audit Report Request Structure
  property_count: 2
  slug: amazon-private-ca-describe-certificate-authority-audit-report-request-structure
- name: Amazon Private CA Describe Certificate Authority Audit Report Response Structure
  property_count: 4
  slug: amazon-private-ca-describe-certificate-authority-audit-report-response-structure
- name: Amazon Private CA Describe Certificate Authority Request Structure
  property_count: 1
  slug: amazon-private-ca-describe-certificate-authority-request-structure
- name: Amazon Private CA Describe Certificate Authority Response Structure
  property_count: 1
  slug: amazon-private-ca-describe-certificate-authority-response-structure
- name: Amazon Private CA Edi Party Name Structure
  property_count: 2
  slug: amazon-private-ca-edi-party-name-structure
- name: Amazon Private CA Extended Key Usage Structure
  property_count: 2
  slug: amazon-private-ca-extended-key-usage-structure
- name: Amazon Private CA Extended Key Usage Type Structure
  property_count: 0
  slug: amazon-private-ca-extended-key-usage-type-structure
- name: Amazon Private CA Extensions Structure
  property_count: 5
  slug: amazon-private-ca-extensions-structure
- name: Amazon Private CA Failure Reason Structure
  property_count: 0
  slug: amazon-private-ca-failure-reason-structure
- name: Amazon Private CA General Name Structure
  property_count: 8
  slug: amazon-private-ca-general-name-structure
- name: Amazon Private CA Get Certificate Authority Certificate Request Structure
  property_count: 1
  slug: amazon-private-ca-get-certificate-authority-certificate-request-structure
- name: Amazon Private CA Get Certificate Authority Certificate Response Structure
  property_count: 2
  slug: amazon-private-ca-get-certificate-authority-certificate-response-structure
- name: Amazon Private CA Get Certificate Authority Csr Request Structure
  property_count: 1
  slug: amazon-private-ca-get-certificate-authority-csr-request-structure
- name: Amazon Private CA Get Certificate Authority Csr Response Structure
  property_count: 1
  slug: amazon-private-ca-get-certificate-authority-csr-response-structure
- name: Amazon Private CA Get Certificate Request Structure
  property_count: 2
  slug: amazon-private-ca-get-certificate-request-structure
- name: Amazon Private CA Get Certificate Response Structure
  property_count: 2
  slug: amazon-private-ca-get-certificate-response-structure
- name: Amazon Private CA Get Policy Request Structure
  property_count: 1
  slug: amazon-private-ca-get-policy-request-structure
- name: Amazon Private CA Get Policy Response Structure
  property_count: 1
  slug: amazon-private-ca-get-policy-response-structure
- name: Amazon Private CA Import Certificate Authority Certificate Request Structure
  property_count: 3
  slug: amazon-private-ca-import-certificate-authority-certificate-request-structure
- name: Amazon Private CA Issue Certificate Request Structure
  property_count: 8
  slug: amazon-private-ca-issue-certificate-request-structure
- name: Amazon Private CA Issue Certificate Response Structure
  property_count: 1
  slug: amazon-private-ca-issue-certificate-response-structure
- name: Amazon Private CA Key Algorithm Structure
  property_count: 0
  slug: amazon-private-ca-key-algorithm-structure
- name: Amazon Private CA Key Storage Security Standard Structure
  property_count: 0
  slug: amazon-private-ca-key-storage-security-standard-structure
- name: Amazon Private CA Key Usage Structure
  property_count: 9
  slug: amazon-private-ca-key-usage-structure
- name: Amazon Private CA List Certificate Authorities Request Structure
  property_count: 3
  slug: amazon-private-ca-list-certificate-authorities-request-structure
- name: Amazon Private CA List Certificate Authorities Response Structure
  property_count: 2
  slug: amazon-private-ca-list-certificate-authorities-response-structure
- name: Amazon Private CA List Permissions Request Structure
  property_count: 3
  slug: amazon-private-ca-list-permissions-request-structure
- name: Amazon Private CA List Permissions Response Structure
  property_count: 2
  slug: amazon-private-ca-list-permissions-response-structure
- name: Amazon Private CA List Tags Request Structure
  property_count: 3
  slug: amazon-private-ca-list-tags-request-structure
- name: Amazon Private CA List Tags Response Structure
  property_count: 2
  slug: amazon-private-ca-list-tags-response-structure
- name: Amazon Private CA Ocsp Configuration Structure
  property_count: 2
  slug: amazon-private-ca-ocsp-configuration-structure
- name: Amazon Private CA Other Name Structure
  property_count: 2
  slug: amazon-private-ca-other-name-structure
- name: Amazon Private CA Permission Structure
  property_count: 6
  slug: amazon-private-ca-permission-structure
- name: Amazon Private CA Policy Information Structure
  property_count: 2
  slug: amazon-private-ca-policy-information-structure
- name: Amazon Private CA Policy Qualifier Id Structure
  property_count: 0
  slug: amazon-private-ca-policy-qualifier-id-structure
- name: Amazon Private CA Policy Qualifier Info Structure
  property_count: 2
  slug: amazon-private-ca-policy-qualifier-info-structure
- name: Amazon Private CA Put Policy Request Structure
  property_count: 2
  slug: amazon-private-ca-put-policy-request-structure
- name: Amazon Private CA Qualifier Structure
  property_count: 1
  slug: amazon-private-ca-qualifier-structure
- name: Amazon Private CA Resource Owner Structure
  property_count: 0
  slug: amazon-private-ca-resource-owner-structure
- name: Amazon Private CA Restore Certificate Authority Request Structure
  property_count: 1
  slug: amazon-private-ca-restore-certificate-authority-request-structure
- name: Amazon Private CA Revocation Configuration Structure
  property_count: 2
  slug: amazon-private-ca-revocation-configuration-structure
- name: Amazon Private CA Revocation Reason Structure
  property_count: 0
  slug: amazon-private-ca-revocation-reason-structure
- name: Amazon Private CA Revoke Certificate Request Structure
  property_count: 3
  slug: amazon-private-ca-revoke-certificate-request-structure
- name: Amazon Private CA S3Object Acl Structure
  property_count: 0
  slug: amazon-private-ca-s3object-acl-structure
- name: Amazon Private CA Signing Algorithm Structure
  property_count: 0
  slug: amazon-private-ca-signing-algorithm-structure
- name: Amazon Private CA Tag Certificate Authority Request Structure
  property_count: 2
  slug: amazon-private-ca-tag-certificate-authority-request-structure
- name: Amazon Private CA Tag Structure
  property_count: 2
  slug: amazon-private-ca-tag-structure
- name: Amazon Private CA Untag Certificate Authority Request Structure
  property_count: 2
  slug: amazon-private-ca-untag-certificate-authority-request-structure
- name: Amazon Private CA Update Certificate Authority Request Structure
  property_count: 3
  slug: amazon-private-ca-update-certificate-authority-request-structure
- name: Amazon Private CA Validity Period Type Structure
  property_count: 0
  slug: amazon-private-ca-validity-period-type-structure
- name: Amazon Private CA Validity Structure
  property_count: 2
  slug: amazon-private-ca-validity-structure
jsonld:
- class_count: 59
  name: Amazon Private Ca Context
  property_count: 99
  slug: amazon-private-ca-context
layout: provider
modified: '2026-09-16'
name: Amazon Private CA
nav: Providers
network: true
overview: 'Amazon Private CA is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including AWS Certificate Manager Private Certificate Authority API, Private Ca Accesscontrolentries API, Private Ca Connectors API, and 5 more. Tagged areas include Amazon Web Services, Certificate Authority, Certificates, PKI, and Security.


  The Amazon Private CA catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Private CA''s developer surface includes CLI, signup flow, API reference, getting-started guide, authentication, developer portal, documentation, and 260 more developer resources.'
plans:
- name: Amazon Private CA Plans Pricing
  plan_count: 10
  slug: amazon-private-ca-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 32
  name: Amazon Private CA Rate Limits
  slug: amazon-private-ca-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Private CA — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-private-ca-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Private CA API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: amazon-private-ca-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon Private CA API Rules
  rule_count: 24
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 10
  slug: amazon-private-ca-spectral-rules
score:
  band: exemplar
  composite: 80.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 78.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.82
  coverage:
    artifact_dirs: 49
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 85.6
    developer_ergonomics: 82.7
    discoverability: 91.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 80.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-private-ca/amazon-private-ca-2026-06-20T171803.png
security:
- kind: authentication
  name: Amazon Private CA Authentication
  slug: amazon-private-ca-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Private CA Domain Security
  slug: amazon-private-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Private CA Vulnerability Disclosure
  slug: amazon-private-ca-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Private CA Trust Center
  slug: amazon-private-ca-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: delete-and-restore-ca
  slug: amazon-private-ca-delete-and-restore-ca
  url: https://artifacts.apis.io/amazon-private-ca/skills/amazon-private-ca-delete-and-restore-ca.md
- name: issue-private-certificate
  slug: amazon-private-ca-issue-private-certificate
  url: https://artifacts.apis.io/amazon-private-ca/skills/amazon-private-ca-issue-private-certificate.md
slug: amazon-private-ca
tags:
- Amazon Web Services
- Certificate Authority
- Certificates
- PKI
- Security
- X.509
- TLS
- IoT
use_cases:
- description: Issue TLS certificates for microservices, APIs, and internal web applications.
  name: TLS for Internal Services
- description: Provision unique X.509 certificates to IoT devices for mutual TLS authentication.
  name: IoT Device Authentication
- description: Issue certificates for user authentication and workload identity in zero-trust architectures.
  name: User and Workload Identity
- description: Sign software artifacts and container images with private CA-issued certificates.
  name: Code Signing
- description: Issue certificates for VPN clients and network devices for mutual authentication.
  name: VPN and Network Security
website: https://aws.amazon.com/private-ca/
---
